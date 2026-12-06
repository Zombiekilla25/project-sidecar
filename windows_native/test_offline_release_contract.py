"""Portable checks of the source lifecycle contract and CUDA atom oracle.

These tests do not execute the Windows PowerShell installer or a CUDA kernel.
"""
import hashlib
import json
import os
import struct
import tempfile
import unittest
from dataclasses import dataclass, replace
from fractions import Fraction
from pathlib import Path, PurePosixPath


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def seal_fixture(path, version):
    path.mkdir()
    (path / "data.txt").write_text(version)
    manifest = path / "manifest.json"
    manifest.write_text(json.dumps({
        "schema": "sidecar.windows.source.v1", "version": version,
        "files": [{"path": "data.txt", "sha256": sha(path / "data.txt")}],
    }))
    return sha(manifest)


def verify_fixture(root, expected):
    manifest = root / "manifest.json"
    if sha(manifest) != expected:
        raise ValueError("manifest hash")
    m = json.loads(manifest.read_text())
    indexed = set()
    for row in m["files"]:
        pathname = PurePosixPath(row["path"])
        path = root / pathname
        if pathname.is_absolute() or ".." in pathname.parts or path.is_symlink():
            raise ValueError("unsafe file")
        if pathname in indexed or sha(path) != row["sha256"]:
            raise ValueError("file identity")
        indexed.add(pathname)
    actual = {PurePosixPath(p.relative_to(root).as_posix()) for p in root.iterdir()
              if p != manifest}
    if indexed != actual:
        raise ValueError("file roster")
    return expected


@dataclass(frozen=True)
class SourceState:
    """Model the version pointer for the same two-release offline fixture."""
    active: str | None = None
    previous: str | None = None
    user_config: str = "preserve"

    def stage(self, path, manifest):
        identity = verify_fixture(path, manifest)
        return self if self.active == identity else replace(self, active=identity, previous=self.active)

    def rollback(self, path, manifest):
        if self.previous != manifest:
            raise ValueError("previous release mismatch")
        verify_fixture(path, manifest)
        return replace(self, active=self.previous, previous=self.active)

    def uninstall(self):
        return replace(self, active=None, previous=None)


def e4m3(value):
    exponent = (value >> 3) & 15
    mantissa = value & 7
    if exponent == 15 and mantissa == 7:
        raise ValueError("nonfinite operand")
    magnitude = (Fraction(mantissa, 8) * Fraction(2) ** -6 if exponent == 0 else
                 (1 + Fraction(mantissa, 8)) * Fraction(2) ** (exponent - 7))
    return -magnitude if value & 128 else magnitude


class SourceReleaseContract(unittest.TestCase):
    def test_pointer_and_tamper(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            p1, p2 = root / "version1", root / "version2"
            h1, h2 = seal_fixture(p1, "v1"), seal_fixture(p2, "v2")
            first = SourceState().stage(p1, h1)
            self.assertIs(first.stage(p1, h1), first)
            second = first.stage(p2, h2)
            self.assertEqual((second.active, second.previous), (h2, h1))
            rolled_back = second.rollback(p1, h1)
            self.assertEqual((rolled_back.active, rolled_back.previous), (h1, h2))
            (p2 / "data.txt").write_text("modified")
            with self.assertRaisesRegex(ValueError, "file identity"):
                rolled_back.rollback(p2, h2)
            self.assertEqual(rolled_back.active, h1)
            removed = rolled_back.uninstall()
            self.assertEqual((removed.active, removed.previous, removed.user_config), (None, None, "preserve"))

    def test_reject_extra_downloaded_file(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "package"
            expected = seal_fixture(root, "v1")
            (root / "extra.txt").write_text("unexpected")
            with self.assertRaisesRegex(ValueError, "file roster"):
                SourceState().stage(root, expected)

    def test_exact_sm120a_atom_known_answers(self):
        # Operand order and expected F32 words of staged fp8_tensor_probe.cu.
        rows = (([0x38] * 32, 0x40, Fraction(1, 2)),
                ([0x01] * 32, 0x01, Fraction(0)),
                ([0x38, 0xB8] * 16, 0x38, Fraction(1)))
        expected = (0x42810000, 0x39000000, 0x3F800000)
        observed = tuple(struct.unpack("<I", struct.pack("<f",
                            float(carry + sum(e4m3(x) * e4m3(b) for x in a))))[0]
                         for a, b, carry in rows)
        self.assertEqual(observed, expected)

    @unittest.skipUnless(os.environ.get("SIDECAR_WINDOWS_COMPONENT_SOURCE"), "optional sealed source path")
    def test_real_staged_source_identity(self):
        root = Path(os.environ["SIDECAR_WINDOWS_COMPONENT_SOURCE"])
        verify_fixture(root, "23c5d09e382f3c135de6b4871df74b7d4b4f5ba011de29fab9f46e3021394b73")
        atom = (root / "fp8_tensor_probe.cu").read_text()
        self.assertIn("mma.sync.aligned.m16n8k32.row.col.kind::f8f6f4.f32.e4m3.e4m3.f32", atom)
        self.assertIn("64.5f, 0x1p-13f, 1.0f", atom)


if __name__ == "__main__":
    unittest.main()
