"""Strict PHK v1 CRC frames for the V3 mailbox."""
import binascii
from dataclasses import dataclass
from enum import IntEnum
import struct

HEADER = struct.Struct("<2sBBBBHH")
CRC = struct.Struct("<I")
MAGIC = b"\xc2\x5a"


class ErrorCode(IntEnum):
    BAD_OPCODE = 1
    BAD_LENGTH = 2
    STALE_JOB = 4
    BUSY = 5
    DUPLICATE_START = 8
    NOT_READY = 9


class ProtocolError(ValueError):
    def __init__(self, code, message):
        self.code = code
        super().__init__(message)


@dataclass(frozen=True)
class Frame:
    opcode: int
    flags: int
    sequence: int
    payload: bytes

    @classmethod
    def decode(cls, raw):
        if len(raw) < HEADER.size + CRC.size:
            raise ValueError("short PHK frame")
        magic, ver, opcode, flags, reserved, sequence, length = HEADER.unpack_from(raw)
        if (magic, ver, reserved) != (MAGIC, 1, 0) or flags not in (0, 1, 3):
            raise ValueError("invalid PHK frame header")
        if len(raw) != HEADER.size + length + CRC.size:
            raise ValueError("PHK frame length mismatch")
        if CRC.unpack_from(raw, len(raw) - CRC.size)[0] != binascii.crc32(raw[:-CRC.size]):
            raise ValueError("PHK frame CRC mismatch")
        return cls(opcode, flags, sequence, raw[HEADER.size:-CRC.size])


def request(opcode, sequence, payload=b""):
    if len(payload) > 144 or not 0 < sequence <= 65535 or not 0 <= opcode < 128:
        raise ValueError("invalid PHK request")
    data = HEADER.pack(MAGIC, 1, opcode, 0, 0, sequence, len(payload)) + payload
    return data + CRC.pack(binascii.crc32(data))
