"""Wire and target edge cases for the independent receipt arithmetic."""
from hashlib import sha256
import struct
import unittest

from audit_geometry import receipt_weight, SPACE


def packet(jackpot, *, rows=16):
    header = bytes(76)
    public = bytearray(240)
    struct.pack_into('<IHBB', public, 108, 1024, 32, 0, 1)
    struct.pack_into('<IBI', public, 116, 16, 0, 16)
    struct.pack_into('<IBI', public, 159, 16, 0, rows)
    public[-32:] = jackpot.to_bytes(32, 'little')
    def double_hash(data):
        return sha256(sha256(data).digest()).digest()
    version = struct.pack('<I', 4)
    commitment = double_hash(header + double_hash(version + public))
    wire = version + commitment + struct.pack('<I', 240) + public + struct.pack('<I', 1) + b'P\x00'
    return header, wire


class WireTests(unittest.TestCase):
    bits = 0x1e0fffff
    work = 262144
    bound = (0xfffff << (8 * 27)) * work

    def test_inclusive_target(self):
        work, expected = receipt_weight(*packet(self.bound), self.bits)
        self.assertEqual(work, self.work)
        self.assertEqual(expected * (self.bound + 1), self.work * SPACE)

    def test_hash_above_bound(self):
        with self.assertRaisesRegex(ValueError, 'exceeds'):
            receipt_weight(*packet(self.bound + 1), self.bits)

    def test_other_geometry_or_header_or_length(self):
        with self.assertRaisesRegex(ValueError, 'geometry'):
            receipt_weight(*packet(0, rows=8), self.bits)
        header,wire = packet(0)
        with self.assertRaisesRegex(ValueError, 'unbound'):
            receipt_weight(bytes([1])+header[1:], wire, self.bits)
        with self.assertRaisesRegex(ValueError, 'incomplete'):
            receipt_weight(header, wire+b'x', self.bits)

    def test_saturated_target(self):
        work, expected = receipt_weight(*packet(SPACE-1), 0x207fffff)
        self.assertEqual(expected, work)

    def test_invalid_target(self):
        for bits in (0, 0x1e800000):
            with self.subTest(bits=bits), self.assertRaisesRegex(ValueError, 'target'):
                receipt_weight(*packet(0), bits)
