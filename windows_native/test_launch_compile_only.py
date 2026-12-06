"""Portable behavioral controls for the separate native compile dispatcher."""
import io
import struct
from unittest import TestCase

from windows_native.launch_compile_only import check_cubin_header, supervise, warm


class FakeJob:
    def __init__(self, assign_failure=False):
        self.events = []
        self.remaining = iter((1, 0))
        self.assign_failure = assign_failure

    def configure(self):
        self.events.append("configure")

    def assign_suspended(self, argv, cwd, env):
        self.events.append(("suspended", argv))
        if self.assign_failure:
            raise RuntimeError("assignment refused")

    def verify(self):
        self.events.append("readback")

    def resume(self):
        self.events.append("resume")

    def active(self):
        return next(self.remaining)

    def exit_code(self):
        return 0

    def stop(self, deadline):
        self.events.append(("drain", deadline))

    def close(self):
        self.events.append("close")


class SupervisionTests(TestCase):
    def run_dispatch(self, job, safety, clock=lambda: 0, ready=lambda: None):
        supervise(job, ["pinned/nvcc.exe", "-cubin"], "cwd", {}, safety, ready,
                  120, clock=clock, pause=lambda _: None)

    def test_direct_job_order_and_drain(self):
        job = FakeJob()
        self.run_dispatch(job, lambda: job.events.append("safety"),
                          ready=lambda: job.events.append("lease"))
        self.assertEqual(job.events, [
            "configure", ("suspended", ["pinned/nvcc.exe", "-cubin"]), "readback",
            "safety", "lease", "resume", "safety", "safety", ("drain", 128), "close",
        ])

    def test_assignment_failure_does_not_resume(self):
        job = FakeJob(assign_failure=True)
        with self.assertRaisesRegex(RuntimeError, "assignment refused"):
            self.run_dispatch(job, lambda: self.fail("unexpected safety read"))
        self.assertNotIn("resume", job.events)
        self.assertEqual(job.events[-2:], [("drain", 128), "close"])

    def test_thermal_refusal_and_timeout_clean_up(self):
        def bad_sample():
            raise ValueError("stale sample")
        job = FakeJob()
        with self.assertRaisesRegex(ValueError, "stale sample"):
            self.run_dispatch(job, bad_sample)
        self.assertNotIn("resume", job.events)
        self.assertEqual(job.events[-2:], [("drain", 128), "close"])
        job = FakeJob()
        ticks = iter((0, 121))
        with self.assertRaisesRegex(ValueError, "work timeout"):
            self.run_dispatch(job, lambda: None, clock=lambda: next(ticks))
        self.assertIn("resume", job.events)
        self.assertEqual(job.events[-2:], [("drain", 128), "close"])

    def test_replaced_or_stale_publisher_cannot_warm(self):
        class Monitor:
            def validate(self, row):
                return row
        first = {"temperature_c": 45, "publisher_instance": "a", "sequence": 1}
        rows = iter((first, dict(first, publisher_instance="b", sequence=2)))
        with self.assertRaisesRegex(ValueError, "publisher replaced"):
            warm(lambda: next(rows), Monitor(), pause=lambda _: None, clock=lambda: 0)
        ticks = iter((0, 0, 5))
        with self.assertRaisesRegex(ValueError, "did not advance"):
            warm(lambda: first, Monitor(), pause=lambda _: None, clock=lambda: next(ticks))
        rows = iter((first, dict(first, sequence=2)))
        result = warm(lambda: next(rows), Monitor(), pause=lambda _: None, clock=lambda: 0)
        self.assertEqual(result["sequence"], 2)


class ArtifactTests(TestCase):
    def test_only_cuda_elf64_container_accepted(self):
        header = bytearray(64)
        header[:7] = b"\x7fELF\x02\x01\x01"
        struct.pack_into("<HI", header, 18, 190, 1)
        struct.pack_into("<H", header, 52, 64)
        check_cubin_header(io.BytesIO(header + b"payload"))
        with self.assertRaisesRegex(ValueError, "only an ELF header"):
            check_cubin_header(io.BytesIO(header))
        struct.pack_into("<H", header, 18, 62)
        with self.assertRaisesRegex(ValueError, "not a CUDA ELF container"):
            check_cubin_header(io.BytesIO(header + b"payload"))

    def test_magic_prefix_and_wrong_class_refused(self):
        for payload in (b"\x7fELF", b"\x7fELF\x01\x01\x01" + bytes(66)):
            with self.subTest(payload=payload[:7]), self.assertRaisesRegex(ValueError, "not ELF64"):
                check_cubin_header(io.BytesIO(payload))
