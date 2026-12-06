"""PHK USER1/2/3 binding over a supplied, exclusively owned scan transport."""
import struct

from board_protocol import CRC, HEADER, ErrorCode, Frame, ProtocolError, request
from canary import MAX_ID, REQUEST, RESPONSE, Session

OPEN, PUT, TAKE, CANCEL = 0x30, 0x31, 0x32, 0x33
HELLO = 1
HELLO_PROFILE = struct.pack("<BBHHHHI", 1, 0, 0x0301, 144, 1, 56, 0x100)
JOB = struct.Struct("<Q32s")
IDENTITY = struct.Struct("<QQ")
SLOT_BYTES = HEADER.size + RESPONSE.size + CRC.size


class PhkMailbox:
    """Serial transaction owner. The injected scan function opens no device here."""

    def __init__(self, scan, polls=64):
        if type(polls) is not int or not 1 <= polls <= 128:
            raise ValueError("invalid USER3 poll cap")
        self.scan = scan
        self.polls = polls
        self.seq = 0
        self.failed = False

    def status(self):
        raw = self.scan(3, bytes(4))
        if type(raw) is not bytes or len(raw) != 4:
            raise RuntimeError("invalid USER3 status size")
        status = int.from_bytes(raw, "little")
        if status & ~3:
            raise RuntimeError("native USER3 reported a transport fault or unknown status")
        return status

    def read_slot(self):
        for _ in range(self.polls):
            if self.status() & 2:
                slot = self.scan(1, bytes(SLOT_BYTES))
                if type(slot) is not bytes or len(slot) != SLOT_BYTES:
                    raise RuntimeError("incomplete USER1 slot")
                payload_size = HEADER.unpack_from(slot)[-1]
                end = HEADER.size + payload_size + CRC.size
                if end > SLOT_BYTES or any(slot[end:]):
                    raise RuntimeError("invalid USER1 frame size or padding")
                return Frame.decode(slot[:end])
        raise TimeoutError("USER1 reply did not commit within the USER3 poll budget")

    def request(self, opcode, payload=b""):
        if self.failed or self.seq == 0xffff:
            raise RuntimeError("retired or exhausted native wire session")
        if type(payload) is not bytes or len(payload) > REQUEST.size:
            raise ValueError("invalid USER2 request length")
        self.seq += 1
        try:
            if self.status() & 2:
                raise RuntimeError("undrained USER1 response before request")
            raw = request(opcode, self.seq, payload)
            echo = self.scan(2, raw)
            if type(echo) is not bytes or len(echo) != len(raw) or any(echo):
                raise RuntimeError("invalid USER2 scan acknowledgment")
            reply = self.read_slot()
            if reply.opcode != opcode | 0x80 or reply.sequence != self.seq or reply.flags not in (1, 3):
                raise RuntimeError("native reply opcode, flags or sequence mismatch")
            if reply.flags == 3:
                if len(reply.payload) != 2:
                    raise RuntimeError("invalid native error length")
                code = ErrorCode(int.from_bytes(reply.payload, "little"))
                return code, b""
            return None, reply.payload
        except BaseException:
            self.failed = True
            raise

    def exchange(self, opcode, payload=b""):
        code, data = self.request(opcode, payload)
        if code is not None:
            raise ProtocolError(code, f"card declined opcode {opcode:#x}")
        return data


class NativeCanary:
    """One retained producer witness and one card result per submitted ticket."""

    def __init__(self, mailbox, keyed_hash):
        self.mailbox = mailbox
        self.host = Session(keyed_hash)
        self.job_digest = None
        if mailbox.exchange(HELLO) != HELLO_PROFILE:
            mailbox.failed = True
            raise RuntimeError("wrong PHK native digest profile")

    def _exact_echo(self, opcode, data):
        if self.mailbox.exchange(opcode, data) != data:
            self.mailbox.failed = True
            raise RuntimeError("native echoed identity mismatch")

    def open_job(self, generation, job_digest):
        if type(generation) is not int or not self.host.generation < generation <= MAX_ID:
            raise ValueError("generation must strictly increase")
        if type(job_digest) is not bytes or len(job_digest) != 32 or not any(job_digest):
            raise ValueError("expected a nonzero SHA-256 job identity")
        self._exact_echo(OPEN, JOB.pack(generation, job_digest))
        self.host.install(generation)
        self.job_digest = job_digest

    def put(self, work):
        native = self.host.request(work)
        try:
            if self.mailbox.exchange(PUT, native) != native[:IDENTITY.size]:
                self.mailbox.failed = True
                raise RuntimeError("native PUT identity mismatch")
        except BaseException:
            self.host.cancel()
            raise

    def cancel(self):
        if self.host.pending is None:
            raise ValueError("no digest to cancel")
        identity = IDENTITY.pack(self.host.generation, self.host.sequence)
        self.host.cancel()
        self.job_digest = None
        self._exact_echo(CANCEL, identity)

    def take(self, attempts=4):
        if type(attempts) is not int or not 1 <= attempts <= 8 or self.host.pending is None:
            raise ValueError("no digest pending or invalid TAKE limit")
        identity = IDENTITY.pack(self.host.generation, self.host.sequence)
        try:
            for _ in range(attempts):
                code, raw = self.mailbox.request(TAKE, identity)
                if code == ErrorCode.NOT_READY:
                    continue
                if code is not None:
                    raise ProtocolError(code, "native TAKE refused")
                return self.host.verify(raw)
            self.mailbox.failed = True
            raise TimeoutError("digest remained unavailable across bounded TAKE requests")
        except BaseException:
            self.host.cancel()
            raise
