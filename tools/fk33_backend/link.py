"""Bounded USER exchanges. Simulator and FTDI links implement the same scan method."""
from contextlib import contextmanager
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import select
import stat
import subprocess
import time


class LineProcess:
    def __init__(self, command, *, timeout, stderr=None, pass_fds=()):
        self.end = time.monotonic() + timeout
        self.child = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                      stderr=stderr, bufsize=0, pass_fds=pass_fds)
        self.pending = b""

    def read(self, seconds=3):
        deadline = min(self.end, time.monotonic() + seconds)
        while b"\n" not in self.pending:
            wait = deadline - time.monotonic()
            if wait <= 0 or not select.select([self.child.stdout], [], [], wait)[0]:
                raise TimeoutError("bounded USER bridge reply timeout")
            incoming = os.read(self.child.stdout.fileno(), 1024)
            if not incoming:
                raise RuntimeError("USER bridge closed before completing the operation")
            self.pending += incoming
            if len(self.pending) > 1024:
                raise RuntimeError("oversized USER bridge reply")
        line, self.pending = self.pending.split(b"\n", 1)
        return line.decode("ascii")

    def command(self, text):
        if time.monotonic() >= self.end:
            raise TimeoutError("USER bridge session deadline elapsed")
        data = text.encode("ascii") + b"\n"
        if len(data) > 330 or not select.select([], [self.child.stdin], [], 1)[1]:
            raise RuntimeError("USER bridge request is oversized or write stalled")
        if os.write(self.child.stdin.fileno(), data) != len(data):
            raise RuntimeError("short USER bridge write")

    def finish(self, request, expected):
        self.command(request)
        if self.read() != expected or self.child.wait(timeout=2) != 0:
            raise RuntimeError("USER bridge failed to close cleanly")

    def close(self):
        if self.child.poll() is None:
            self.child.terminate()
            try:
                self.child.wait(timeout=1)
            except subprocess.TimeoutExpired:
                self.child.kill()
                self.child.wait(timeout=1)
        self.child.stdin.close()
        self.child.stdout.close()


class SimulatedScans:
    def __init__(self, process):
        self.process = process
        self.count = 0

    def scan(self, chain, data):
        self.process.command(f"{chain} {len(data)} {data[::-1].hex()}")
        line = self.process.read()
        if not re.fullmatch(r"SCAN_REPLY [0-9a-f]{316}", line):
            raise RuntimeError("unexpected RTL simulation scan response")
        self.count += 1
        return bytes.fromhex(line[11:])[::-1][:len(data)]


class FtdiScans:
    def __init__(self, process):
        if process.read(seconds=8) != "READY":
            raise RuntimeError("native bridge did not establish exact device identity")
        self.process = process
        self.count = 0

    def scan(self, chain, data):
        if chain not in (1, 2, 3) or not 0 < len(data) <= 158:
            raise ValueError("invalid bounded USER scan")
        self.process.command(f"{chain} {data.hex()}")
        reply = self.process.read()
        if not re.fullmatch(r"SCAN [0-9a-f]+", reply) or len(reply) != 5 + 2 * len(data):
            raise RuntimeError("invalid native USER scan response")
        self.count += 1
        return bytes.fromhex(reply[5:])


@contextmanager
def simulated(image):
    process = LineProcess(["vvp", str(image)], timeout=25)
    scans = SimulatedScans(process)
    try:
        yield scans.scan
        process.finish("0", f"SCAN_TERMINAL commands={scans.count}")
    finally:
        process.close()


HEX256 = re.compile(r"[0-9a-f]{64}")


def sha_file(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def validate_permit(p, binary, job_identity, generation, now):
    record = {"schema", "window_start", "window_end", "serial", "usb_path", "idcode",
              "bridge_sha256", "job_sha256", "generation", "candidate_sha256", "restore_sha256",
              "candidate_resident_verified", "restore_verified", "exclusive_owner"}
    if not isinstance(p, dict) or set(p) != record or p["schema"] != "sidecar-fk33-v3-one-use":
        raise ValueError("unexpected native permit schema")
    start, end = p["window_start"], p["window_end"]
    if not all(type(t) is int for t in (start, end)) or not start <= now <= end - 25 or end - start > 600:
        raise ValueError("native permit has no full remaining bridge window")
    if not all(isinstance(p[k], str) and HEX256.fullmatch(p[k])
               for k in ("bridge_sha256", "job_sha256", "candidate_sha256", "restore_sha256")):
        raise ValueError("native permit is missing exact image, job or bridge pins")
    if (p["bridge_sha256"] != sha_file(binary) or p["job_sha256"] != job_identity.hex()
            or type(p["generation"]) is not int or p["generation"] != generation
            or p["candidate_resident_verified"] is not True or p["restore_verified"] is not True
            or not isinstance(p["exclusive_owner"], str) or not p["exclusive_owner"]):
        raise ValueError("native permit, compatible image or restoration gate failed")
    if (not re.fullmatch(r"1533[0-9]{8}", p["serial"])
            or not re.fullmatch(r"[1-9][0-9]*-[1-9][0-9]*(\.[1-9][0-9]*){0,6}", p["usb_path"])
            or not re.fullmatch(r"[0-9a-f]4b69093", p["idcode"])):
        raise ValueError("native permit has the wrong card descriptor")


@contextmanager
def native(binary, permit, permit_sha, job_identity, generation):
    """Consume a pre-issued custody receipt before any FTDI call.

    The trusted issuer independently certifies resident and restore identity.
    The helper opens only the descriptor in that receipt and uses no programming IR.
    """
    binary = binary.resolve(strict=True)
    used_dir = os.open(permit.parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    fd = executable = None
    try:
        parent = os.fstat(used_dir)
        fd = os.open(permit.name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_CLOEXEC, dir_fd=used_dir)
        executable = os.open(binary, os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC)
        mode = os.fstat(executable).st_mode
        if not stat.S_ISREG(mode) or mode & 0o022:
            raise ValueError("bridge executable must be an ordinary non-writable file")
        pinned_binary = Path(f"/proc/self/fd/{executable}")
        st = os.fstat(fd)
        if (not stat.S_ISREG(st.st_mode) or st.st_nlink != 1
                or parent.st_uid != os.geteuid() or parent.st_mode & 0o077
                or st.st_uid != os.geteuid() or st.st_mode & 0o077 or st.st_size > 4096):
            raise ValueError("native permit must be a bounded owner-only file in a private directory")
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        raw = os.read(fd, 4097)
        if hashlib.sha256(raw).hexdigest() != permit_sha:
            raise ValueError("native permit digest mismatch")
        data = json.loads(raw)
        validate_permit(data, pinned_binary, job_identity, generation, time.time())
        # This marker is never removed by this runner, including after a failed OPEN.
        used = os.open("USED", os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600,
                       dir_fd=used_dir)
        with os.fdopen(used, "wb") as stream:
            stream.write(permit_sha.encode("ascii") + b"\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.fsync(used_dir)
        if data["window_end"] - time.time() < 25:
            raise TimeoutError("native permit expired before device launch")
        process = LineProcess([str(pinned_binary), data["serial"], data["usb_path"], data["idcode"], str(fd)],
                              timeout=25, pass_fds=(fd, executable))
        try:
            scans = FtdiScans(process)
            yield scans.scan
            process.finish("DONE", f"CLOSED {scans.count}")
        finally:
            process.close()
    finally:
        for handle in (executable, fd, used_dir):
            if handle is not None:
                os.close(handle)
