"""Read-only NVIDIA inventory for the post-beta Windows workstream.

This module is an advisory snapshot only. It never grants a resource lease,
starts a workload, changes driver state, or treats missing telemetry as idle.
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import math
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass, asdict
from typing import Callable, Sequence


QUERY_FIELDS = (
    "index,uuid,name,temperature.gpu,power.draw,memory.total,memory.used,utilization.gpu"
)
QUERY_ARGS = (
    "--query-gpu=index,uuid,name,temperature.gpu,power.draw,memory.total,memory.used,utilization.gpu",
    "--format=csv,noheader,nounits",
)
UUID_RE = re.compile(r"^GPU-[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$", re.IGNORECASE)
MAX_OUTPUT_BYTES = 64 * 1024


@dataclass(frozen=True)
class Thresholds:
    max_idle_temperature_c: float = 75.0
    max_memory_used_percent: float = 90.0
    max_utilization_percent: float = 10.0

    def validate(self) -> None:
        values = asdict(self)
        if any(not math.isfinite(v) for v in values.values()):
            raise ValueError("thresholds must be finite numbers")
        if not 1 <= self.max_idle_temperature_c <= 110:
            raise ValueError("temperature threshold must be in [1, 110] C")
        if not 1 <= self.max_memory_used_percent <= 100:
            raise ValueError("memory threshold must be in [1, 100] percent")
        if not 0 <= self.max_utilization_percent <= 100:
            raise ValueError("utilization threshold must be in [0, 100] percent")


@dataclass(frozen=True)
class Device:
    index: int
    uuid: str
    name: str
    temperature_c: float
    power_draw_w: float
    memory_total_mib: int
    memory_used_mib: int
    utilization_percent: float
    state: str


def _number(value: str, label: str) -> float:
    value = value.strip()
    if not value or value.lower() in {"n/a", "[not supported]", "unknown", "-"}:
        raise ValueError(f"missing {label}")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"non-finite {label}")
    return result


def _integer(value: str, label: str) -> int:
    number = _number(value, label)
    if number < 0 or not number.is_integer():
        raise ValueError(f"invalid {label}")
    return int(number)


def parse_inventory(output: str, thresholds: Thresholds = Thresholds()) -> list[Device]:
    """Parse strict nvidia-smi CSV; malformed or incomplete rows fail closed."""
    thresholds.validate()
    if len(output.encode("utf-8", errors="strict")) > MAX_OUTPUT_BYTES:
        raise ValueError("nvidia-smi output exceeds the bounded size")
    if not output.strip():
        raise ValueError("empty nvidia-smi output")

    reader = csv.reader(io.StringIO(output, newline=""), strict=True, skipinitialspace=True)
    devices: list[Device] = []
    seen_indices: set[int] = set()
    seen_uuids: set[str] = set()
    for row in reader:
        if len(row) != 8:
            raise ValueError("unexpected nvidia-smi row width")
        index = _integer(row[0], "index")
        uuid = row[1].strip()
        canonical_uuid = uuid.lower()
        if not UUID_RE.fullmatch(uuid):
            raise ValueError("invalid GPU UUID")
        name = row[2].strip()
        if not name or len(name) > 128:
            raise ValueError("invalid GPU name")
        temperature = _number(row[3], "temperature")
        power = _number(row[4], "power draw")
        total = _integer(row[5], "memory total")
        used = _integer(row[6], "memory used")
        utilization = _number(row[7], "utilization")
        if (temperature < 0 or temperature > 150 or power < 0 or total <= 0
                or used > total or utilization < 0 or utilization > 100):
            raise ValueError("out-of-range GPU telemetry")
        if index in seen_indices or canonical_uuid in seen_uuids:
            raise ValueError("duplicate GPU identity")
        seen_indices.add(index)
        seen_uuids.add(canonical_uuid)

        memory_percent = (used / total) * 100.0
        busy = (temperature >= thresholds.max_idle_temperature_c
                or memory_percent >= thresholds.max_memory_used_percent
                or utilization >= thresholds.max_utilization_percent)
        devices.append(Device(index, canonical_uuid, name, temperature, power,
                              total, used, utilization, "BUSY" if busy else "IDLE"))
    if not devices:
        raise ValueError("no GPU rows returned")
    return sorted(devices, key=lambda device: device.index)


def snapshot(
    runner: Callable[..., subprocess.CompletedProcess[str]] | None = None,
    thresholds: Thresholds = Thresholds(),
    binary: str | None = None,
    timeout_s: float = 5.0,
) -> dict:
    """Collect one bounded read-only inventory. This never authorizes allocation."""
    thresholds.validate()
    if not math.isfinite(timeout_s) or not 0.1 <= timeout_s <= 30:
        raise ValueError("timeout must be finite and between 0.1 and 30 seconds")
    resolved = binary or shutil.which("nvidia-smi")
    if not resolved:
        return {"schema": "sidecar.windows.gpu-preflight.v1", "state": "UNKNOWN",
                "allocation_authorized": False, "reason": "nvidia-smi not found", "devices": []}
    call = runner or subprocess.run
    try:
        result = call([resolved, *QUERY_ARGS], capture_output=True, text=True,
                      encoding="utf-8", errors="strict", timeout=timeout_s,
                      check=False, shell=False)
        if result.returncode != 0:
            raise RuntimeError(f"nvidia-smi exited {result.returncode}")
        if len(result.stdout.encode("utf-8", errors="strict")) > MAX_OUTPUT_BYTES:
            raise ValueError("nvidia-smi output exceeds the bounded size")
        devices = parse_inventory(result.stdout, thresholds)
        state = "BUSY" if any(device.state == "BUSY" for device in devices) else "IDLE"
        return {"schema": "sidecar.windows.gpu-preflight.v1", "state": state,
                "allocation_authorized": False, "reason": None,
                "query_fields": QUERY_FIELDS, "devices": [asdict(d) for d in devices]}
    except (OSError, UnicodeError, subprocess.TimeoutExpired, RuntimeError, ValueError,
            csv.Error) as exc:
        return {"schema": "sidecar.windows.gpu-preflight.v1", "state": "UNKNOWN",
                "allocation_authorized": False, "reason": str(exc)[:240], "devices": []}


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--nvidia-smi", help="explicit nvidia-smi path; default searches PATH")
    parser.add_argument("--timeout", type=float, default=5.0, help="query timeout, 0.1..30 seconds")
    parser.add_argument("--max-idle-temperature-c", type=float, default=75.0)
    parser.add_argument("--max-memory-used-percent", type=float, default=90.0)
    parser.add_argument("--max-utilization-percent", type=float, default=10.0)
    args = parser.parse_args(argv)
    try:
        limits = Thresholds(args.max_idle_temperature_c,
                            args.max_memory_used_percent,
                            args.max_utilization_percent)
        result = snapshot(thresholds=limits, binary=args.nvidia_smi,
                          timeout_s=args.timeout)
    except (ValueError, TypeError) as exc:
        result = {"schema": "sidecar.windows.gpu-preflight.v1", "state": "UNKNOWN",
                  "allocation_authorized": False, "reason": str(exc)[:240], "devices": []}
    print(json.dumps(result, sort_keys=True, allow_nan=False))
    return 0 if result["state"] != "UNKNOWN" else 2


if __name__ == "__main__":
    raise SystemExit(main())
