"""One-shot native compiler dispatch. No shell, script policy change or CUDA execution."""
import hashlib
import json
import os
from pathlib import Path, PureWindowsPath
import stat
import struct
import subprocess
import sys
import time

if __package__:
    from .compile_receipt import DIRECT_DISPATCH, HOST, need, pinned_file, validate
    from .retained_cpu_feed import CpuMonitor
else:
    from compile_receipt import DIRECT_DISPATCH, HOST, need, pinned_file, validate
    from retained_cpu_feed import CpuMonitor


HERE = Path(__file__).resolve().parent
FEED = PureWindowsPath(r"C:\Sidecar\handoffs\lhm-admin-20261129\CpuFeed.exe")
SOURCE_FILES = ("fp8_tensor_probe.cu", "device_test_common.cuh")
BUNDLE = ("launch_compile_only.py", "win_job_native.py", "compile_receipt.py",
          "retained_cpu_feed.py", "sm120a-compile-intake.json")


def plain(path, directory=False):
    for entry in (path, *path.parents):
        info = entry.lstat()
        need(not info.st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT,
             f"reparse point refused: {entry.name}")
    need(path.is_dir() if directory else path.is_file(), f"wrong path type: {path.name}")
    return path


def digest(path):
    with plain(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def expect(path, expected):
    need(digest(path) == expected, f"identity differs: {path.name}")


def check_cubin_header(stream):
    """Validate the container identity without loading or executing CUDA code."""
    header = stream.read(64)
    need(len(header) == 64 and header[:7] == b"\x7fELF\x02\x01\x01",
         "compiler output is not ELF64 little-endian")
    machine, version = struct.unpack_from("<HI", header, 18)
    header_bytes, = struct.unpack_from("<H", header, 52)
    need(machine == 190 and version == 1 and header_bytes == 64,
         "compiler output is not a CUDA ELF container")
    need(bool(stream.read(1)), "compiler output contains only an ELF header")


def verify_bundle(receipt):
    hashes = {name: digest(HERE / name) for name in BUNDLE}
    encoded = json.dumps(hashes, sort_keys=True, separators=(",", ":")).encode()
    need(hashlib.sha256(encoded).hexdigest() == receipt["launcher_bundle_sha256"],
         "launcher bundle differs from exact reviewed source")
    return json.loads((HERE / "sm120a-compile-intake.json").read_bytes())


def check_inputs(receipt, intake, source):
    fields = ("workspace_source_manifest_sha256", "kernel_sha256", "include_sha256")
    files = ("manifest.json", *SOURCE_FILES)
    expected = (intake["package_manifest_sha256"],
                *(intake["source_files"][name] for name in SOURCE_FILES))
    for field, name, pin in zip(fields, files, expected):
        need(receipt[field] == pin, f"wrong reference pin: {name}")
        expect(source / name, pin)
    for role in ("nvcc", "cl", "link"):
        entry = receipt[role]
        need(entry["sha256"] == intake["tool_observed"]["windows_executable_sha256"][role],
             f"wrong inventoried compiler: {role}")
        expect(Path(entry["path"]), entry["sha256"])
    need(Path(receipt["cl"]["path"]).parent == Path(receipt["link"]["path"]).parent,
         "MSVC compiler and linker directory disagree")


def observe(reader, monitor, cutoff):
    row = monitor.validate(reader())
    need(row["temperature_c"] < cutoff, f"CPU Package reached the {cutoff} C guard")
    return row


def warm(reader, monitor, pause=time.sleep, clock=time.monotonic):
    first = observe(reader, monitor, 70)
    deadline = clock() + 5
    while clock() < deadline:
        pause(0.25)
        row = observe(reader, monitor, 70)
        need(row["publisher_instance"] == first["publisher_instance"], "publisher replaced during admission")
        if row["sequence"] > first["sequence"] and clock() <= deadline:
            return row
    raise ValueError("CPU Package publisher did not advance in five seconds")


def supervise(job, argv, cwd, env, safety, ready, deadline,
              clock=time.monotonic, pause=time.sleep):
    try:
        job.configure()
        job.assign_suspended(argv, cwd, env)
        job.verify()
        safety()
        ready()
        need(clock() < deadline, "work deadline before resume")
        job.resume()
        while job.active():
            need(clock() < deadline, "compiler work timeout")
            safety()
            need(clock() < deadline, "compiler work timeout")
            pause(min(0.25, max(0, deadline - clock())))
        need(clock() < deadline, "compiler completion outside work deadline")
        exit_code = job.exit_code()
        need(exit_code == 0, f"compiler exit code {exit_code}")
        safety()
        need(clock() < deadline, "terminal safety read exceeded work deadline")
    finally:
        try:
            job.stop(deadline + 8)
        finally:
            job.close()


def record_once(path, data):
    with path.open("x", encoding="utf-8") as stream:
        json.dump(data, stream, sort_keys=True)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())


def compiler_env(receipt, scratch):
    keys = ("INCLUDE", "LIB", "LIBPATH")
    sdk = {key: os.environ.get(key, "") for key in keys}
    check = hashlib.sha256(json.dumps(sdk, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    need(all(sdk.values()) and check == receipt["sdk_environment_sha256"],
         "x64 Developer Command Prompt environment differs from reviewed SDK paths")
    root = os.environ["SystemRoot"]
    cl = Path(receipt["cl"]["path"]).parent
    nvcc = Path(receipt["nvcc"]["path"]).parent
    return {**sdk, "SystemRoot": root, "WINDIR": root,
            "PATH": os.pathsep.join(map(str, (cl, nvcc, Path(root) / "System32", Path(root)))),
            "TEMP": str(scratch), "TMP": str(scratch), "CUDA_VISIBLE_DEVICES": "-1"}


def execute(receipt_path, receipt_sha):
    need(os.name == "nt", "native Windows required")
    import msvcrt
    need(os.environ.get("COMPUTERNAME", "").upper() == HOST, "wrong Windows host")
    need(receipt_path.is_absolute(), "receipt path must be absolute")
    raw = plain(receipt_path).read_bytes()
    receipt = validate(raw, receipt_sha, time.time())
    need(receipt["dispatch"] == DIRECT_DISPATCH, "wrong compile dispatcher")
    intake = verify_bundle(receipt)
    if __package__:
        from .win_job_native import NativeJob, check_host
    else:
        from win_job_native import NativeJob, check_host
    interpreter = receipt["restricted_launcher"]
    need(Path(interpreter["path"]) == Path(sys.executable), "wrong Python executable")
    expect(Path(interpreter["path"]), interpreter["sha256"])
    need(pinned_file(receipt["cpu_feed_reader"], ".exe") == FEED, "wrong CPU Package reader")
    reader_file = Path(FEED)
    reader_sha = receipt["cpu_feed_reader"]["sha256"]
    boot = receipt["boot_epoch_unix"]
    need(type(boot) is int and boot > 0, "missing same-boot anchor")
    lock = plain(Path(receipt["owner_lock_path"]))
    source = plain(Path(receipt["staging_root"]), directory=True)
    output = Path(receipt["output_file"])
    temp = plain(Path(os.environ["TEMP"]), directory=True)
    need(output.parent.parent == temp and not os.path.lexists(output.parent), "output root must be new under owner TEMP")
    check_inputs(receipt, intake, source)
    env = compiler_env(receipt, output.parent)

    def reader():
        expect(reader_file, reader_sha)
        return subprocess.run([str(reader_file)], stdin=subprocess.DEVNULL, capture_output=True,
                              timeout=2, check=True).stdout

    monitor = CpuMonitor()
    with lock.open("r+b") as held:
        need(os.path.samestat(lock.stat(), os.fstat(held.fileno())),
             "owner lock identity differs")
        msvcrt.locking(held.fileno(), msvcrt.LK_NBLCK, 1)
        need(hashlib.file_digest(held, "sha256").hexdigest() == receipt["owner_lock_sha256"],
             "wrong existing owner lock")
        check_host(boot, 8 * 1024**3)
        warm_sample = warm(reader, monitor)
        now = time.time()
        validate(raw, receipt_sha, now)
        deadline = time.monotonic() + min(120, receipt["hard_end_unix"] - now - 8)
        record_once(lock.parent / ("compile-" + receipt["allocation_id"] + ".used"),
                    {"receipt_sha256": receipt_sha})
        output.parent.mkdir()
        terminal = {"receipt_sha256": receipt_sha, "allocation_id": receipt["allocation_id"],
                    "status": "FAIL", "warm_cpu_c": warm_sample["temperature_c"]}

        next_read = 0.0

        def safety():
            nonlocal next_read
            check_host(boot, 8 * 1024**3)
            if time.monotonic() >= next_read:
                row = observe(reader, monitor, 80)
                need(row["publisher_instance"] == warm_sample["publisher_instance"],
                     "CPU Package publisher changed")
                terminal["last_cpu_c"] = row["temperature_c"]
                next_read = time.monotonic() + 0.75

        try:
            supervise(NativeJob(receipt["allocation_id"], receipt["limits"]), receipt["argv"],
                      source, env, safety, lambda: validate(raw, receipt_sha, time.time()), deadline)
            with plain(output).open("rb") as stream:
                check_cubin_header(stream)
                stream.seek(0)
                cubin_sha256 = hashlib.file_digest(stream, "sha256").hexdigest()
            terminal.update(status="PASS_COMPILE_ONLY", cubin_sha256=cubin_sha256)
        except BaseException as exc:
            terminal.update(error_type=type(exc).__name__, reason=str(exc))
            raise
        finally:
            record_once(output.parent / "TERMINAL.json", terminal)


def main():
    if len(sys.argv) != 3:
        print("usage: launch_compile_only.py ABS_RECEIPT RECEIPT_SHA256", file=sys.stderr)
        return 2
    try:
        execute(Path(sys.argv[1]), sys.argv[2])
    except (OSError, KeyError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
        print(f"compile-only refused or failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
