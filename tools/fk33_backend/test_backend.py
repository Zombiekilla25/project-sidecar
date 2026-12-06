import base64
import hashlib
import json
from pathlib import Path
import tempfile
import time
import unittest

from backend import BackendResult, encode_submission, simulated_receipt
from board_protocol import Frame, request
from link import native, sha_file, validate_permit
from producer import DenseJob, FIXTURE_BITS, compact_target, digest, fixture, inspect_proof


class ProducerTests(unittest.TestCase):
    def test_independently_pinned_proof_and_digest(self):
        case = fixture()
        raw = case.proof()
        work = inspect_proof(case.job, raw)
        self.assertEqual(work, case.work())
        self.assertEqual(hashlib.sha256(raw).hexdigest(), "06ed556179aad1def1a7eaf4822d7babfb5721e8c6176ddce3ead032d3c26334")
        self.assertEqual(digest(work.transcript, work.key).hex(), "05c0617178810dd8f5019b6105714addb55ea8f5b12224bb6d8bf40c8fa28e53")
        for changed in (31, 48, len(raw) - 1):
            malformed = bytearray(raw)
            malformed[changed] ^= 1
            with self.assertRaises(ValueError):
                inspect_proof(case.job, bytes(malformed))

    def test_wrong_header_and_original_target_refuse(self):
        case = fixture()
        for job in (fixture(FIXTURE_BITS).job, DenseJob(b"\x02" + case.job.header[1:], case.job.base_target, "changed")):
            with self.assertRaises(ValueError):
                inspect_proof(job, case.proof())
        for bits in (0, 0x20800000, 0xff100000):
            with self.assertRaises(ValueError):
                compact_target(bits)

    def test_encoder_local_receipt_only_and_wrong_job_refusal(self):
        case = fixture()
        proof = case.proof()
        wire = encode_submission(case.job, proof)
        result = BackendResult(case.job.identity().hex(), 2, proof, wire)
        self.assertFalse(simulated_receipt(result, case.job)["submitted_to_pool"])
        corrupt = json.loads(wire)
        corrupt["params"]["plain_proof"] = base64.b64encode(b"not gzip").decode("ascii")
        with self.assertRaises(OSError):
            simulated_receipt(BackendResult(result.job_sha256, 2, proof, json.dumps(corrupt).encode()), case.job)
        with self.assertRaises(ValueError):
            simulated_receipt(result, fixture(FIXTURE_BITS).job)

    def test_phk_crc_and_144_byte_payload(self):
        encoded = request(0x31, 42, bytes(range(144)))
        self.assertEqual(len(encoded), 158)
        self.assertEqual(Frame.decode(encoded).sequence, 42)
        with self.assertRaisesRegex(ValueError, "CRC"):
            Frame.decode(encoded[:-1] + bytes([encoded[-1] ^ 1]))
        with self.assertRaises(ValueError):
            request(0x31, 42, bytes(145))


class PermitTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.bridge = self.root / "marker-bridge"
        # A synthetic subprocess, no device or native library. Tests the same
        # pinned-fd startup, scan, close and single-use refusal as the real link.
        self.bridge.write_text("#!/bin/sh\nprintf 'READY\\n'\nread c p\nprintf 'SCAN 00000000\\n'\nread q\n[ \"$q\" = DONE ] || exit 2\nprintf 'CLOSED 1\\n'\n")
        self.bridge.chmod(0o700)
        self.identity = bytes(range(32))
        self.permit = self.root / "permit.json"
        now = int(time.time())
        self.data = dict(schema="sidecar-fk33-v3-one-use", window_start=now - 1,
                         window_end=now + 120, serial="153300001234", usb_path="1-2.2",
                         idcode="04b69093", bridge_sha256=sha_file(self.bridge),
                         job_sha256=self.identity.hex(), generation=2, candidate_sha256="5" * 64,
                         restore_sha256="7" * 64, candidate_resident_verified=True,
                         restore_verified=True, exclusive_owner="offline-fixture")

    def write(self):
        self.permit.write_text(json.dumps(self.data))
        self.permit.chmod(0o600)
        return sha_file(self.permit)

    def test_one_use_fenced_and_bounded_bridge(self):
        sha = self.write()
        with native(self.bridge, self.permit, sha, self.identity, 2) as scan:
            self.assertEqual(scan(3, bytes(4)), bytes(4))
        self.assertEqual((self.root / "USED").read_text().strip(), sha)
        with self.assertRaises(FileExistsError), native(self.bridge, self.permit, sha, self.identity, 2):
            self.fail("permit replay reached bridge")

    def test_capacity_gates_before_device_open(self):
        for field, invalid in (("candidate_resident_verified", False), ("restore_verified", False),
                               ("generation", 3), ("serial", "*"), ("window_end", 0),
                               ("job_sha256", "7" * 64), ("bridge_sha256", "4" * 64)):
            with self.subTest(field=field):
                record = dict(self.data, **{field: invalid})
                with self.assertRaises(ValueError):
                    validate_permit(record, self.bridge, self.identity, 2, time.time())
        self.assertFalse((self.root / "USED").exists())

    def test_wrong_digest_and_symlink_refuse_before_use(self):
        digest = self.write()
        with self.assertRaisesRegex(ValueError, "digest mismatch"), native(self.bridge, self.permit, "0" * 64, self.identity, 2):
            self.fail("wrong receipt reached bridge")
        other = self.root / "linked.json"
        other.symlink_to(self.permit)
        with self.assertRaises(OSError), native(self.bridge, other, digest, self.identity, 2):
            self.fail("symlink reached bridge")
        self.assertFalse((self.root / "USED").exists())


if __name__ == "__main__":
    unittest.main()
