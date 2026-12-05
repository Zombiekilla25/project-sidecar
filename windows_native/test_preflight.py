import json
import math
import subprocess
import unittest

from .preflight import QUERY_ARGS, Thresholds, parse_inventory, snapshot


UUID0 = "GPU-12345678-1234-1234-1234-1234567890ab"
UUID1 = "GPU-abcdefab-cdef-abcd-efab-cdefabcdefab"


def row(index="0", uuid=UUID0, name="RTX 3080", temp="40", power="75.5",
        total="10240", used="128", util="0"):
    return f'{index}, {uuid}, "{name}", {temp}, {power}, {total}, {used}, {util}\n'


class PreflightTests(unittest.TestCase):
    def test_idle_is_advisory_only(self):
        result = snapshot(lambda *a, **k: subprocess.CompletedProcess(a[0], 0, row(), ""),
                          binary="nvidia-smi")
        self.assertEqual(result["state"], "IDLE")
        self.assertFalse(result["allocation_authorized"])
        self.assertEqual(result["devices"][0]["state"], "IDLE")
        self.assertEqual(result["query_fields"],
                         "index,uuid,name,temperature.gpu,power.draw,memory.total,memory.used,utilization.gpu")

    def test_busy_thresholds_are_configurable(self):
        data = row(temp="74", used="8192", util="1")
        device = parse_inventory(data, Thresholds(max_memory_used_percent=70))[0]
        self.assertEqual(device.state, "BUSY")

    def test_missing_telemetry_fails_closed(self):
        result = snapshot(lambda *a, **k: subprocess.CompletedProcess(a[0], 0, row(power="N/A"), ""),
                          binary="nvidia-smi")
        self.assertEqual(result["state"], "UNKNOWN")
        self.assertFalse(result["allocation_authorized"])
        self.assertEqual(result["devices"], [])

    def test_duplicate_uuid_case_fails_closed(self):
        text = row(index="0", uuid=UUID0) + row(index="1", uuid=UUID0.lower())
        with self.assertRaisesRegex(ValueError, "duplicate"):
            parse_inventory(text)

    def test_malformed_or_truncated_csv_fails_closed(self):
        for text in (row()[:-2], row().replace(", 0\n", ", 0, extra\n"), ""):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    parse_inventory(text)

    def test_nonfinite_and_out_of_range_values_fail_closed(self):
        for data in (row(temp="nan"), row(power="inf"), row(util="101"), row(total="1", used="2")):
            with self.subTest(data=data):
                with self.assertRaises(ValueError):
                    parse_inventory(data)

    def test_failed_command_and_decode_errors_are_json_unknown(self):
        for runner in (
            lambda *a, **k: subprocess.CompletedProcess(a[0], 1, "", "denied"),
            lambda *a, **k: (_ for _ in ()).throw(UnicodeError("bad bytes")),
        ):
            out = snapshot(runner, binary="nvidia-smi")
            self.assertEqual(out["state"], "UNKNOWN")
            self.assertFalse(out["allocation_authorized"])
            json.dumps(out, allow_nan=False)

    def test_invalid_thresholds_and_timeout_are_rejected(self):
        with self.assertRaises(ValueError):
            Thresholds(max_idle_temperature_c=math.nan).validate()
        with self.assertRaises(ValueError):
            snapshot(binary="nvidia-smi", timeout_s=0)

    def test_binary_missing_is_unknown(self):
        result = snapshot(binary="/does/not/exist")
        self.assertEqual(result["state"], "UNKNOWN")
        self.assertFalse(result["allocation_authorized"])

    def test_query_uses_argv_and_no_shell(self):
        observed = {}
        def runner(argv, **kwargs):
            observed["argv"] = argv
            observed.update(kwargs)
            return subprocess.CompletedProcess(argv, 0, row(), "")
        snapshot(runner, binary="C:/Windows/System32/nvidia-smi.exe")
        self.assertEqual(observed["argv"], ["C:/Windows/System32/nvidia-smi.exe", *QUERY_ARGS])
        self.assertFalse(observed["shell"])
        self.assertGreaterEqual(observed["timeout"], 0.1)


if __name__ == "__main__":
    unittest.main()
