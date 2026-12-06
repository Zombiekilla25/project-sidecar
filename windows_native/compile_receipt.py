"""Coordinator-side validation for a Windows compile-only receipt.

This module never launches a process. A qualified native launcher must verify
the same receipt, apply and read back the Job Object, and supervise the child.
"""
import hashlib
import json
from pathlib import PureWindowsPath
import re


SHA = re.compile(r"[0-9a-f]{64}")
ID = re.compile(r"[0-9a-f]{32}")
SCHEMA = "sidecar-win-sm120a-compile-v1"
HOST = "5060_TEST"
DIRECT_DISPATCH = "direct-nvcc-job-v1"
ARGS = ("-std=c++17", "-arch=sm_120a", "-cubin", "fp8_tensor_probe.cu", "-o", "fp8-tensor-sm120a.cubin")
LIMITS = {
    "job_cpu_rate_units": 600,
    "job_commit_limit_bytes": 2 * 1024**3,
    "job_active_process_limit": 6,
    "work_seconds": 120,
    "cleanup_seconds": 8,
    "assign_suspended_before_resume": True,
    "verify_limits_before_resume": True,
    "kill_on_job_close": True,
}
FORBIDDEN = ("gpu_work", "network_workload", "install_packages", "policy_change", "run_output")


def need(condition, reason):
    if not condition:
        raise ValueError(reason)


def pinned_file(entry, suffix):
    path = PureWindowsPath(entry["path"])
    need(path.is_absolute() and bool(re.fullmatch(r"[A-Za-z]:",path.drive))
         and path.suffix.lower() == suffix and ".." not in path.parts
         and SHA.fullmatch(entry["sha256"]), "missing or unsafe exact executable pin")
    return path


def validate(raw, digest, now):
    need(hashlib.sha256(raw).hexdigest() == digest, "receipt bytes changed")
    r = json.loads(raw)
    need(r["schema"] == SCHEMA and r["status"] == "RELEASED_ONE_SHOT"
         and r["host"].upper() == HOST and ID.fullmatch(r["allocation_id"])
         and r["issuer"] == "LEFT" and r["dispatcher"] == "MIDDLE", "wrong receipt authority or scope")
    need(all(r[key] is False for key in FORBIDDEN), "scope includes unapproved execution")
    need(r["limits"] == LIMITS, "job limits differ from reviewed envelope")
    start, latest, hard_end = (r[key] for key in ("not_before_unix","latest_start_unix","hard_end_unix"))
    need(all(type(value) is int for value in (start,latest,hard_end))
         and start <= now <= latest and hard_end == latest + 128 and hard_end - now >= 38,
         "stale receipt or insufficient cleanup window")
    for field in ("boot_evidence_sha256", "owner_snapshot_sha256", "thermal_evidence_sha256",
                  "workspace_source_manifest_sha256", "kernel_sha256", "include_sha256",
                  "launcher_review_sha256"):
        need(bool(SHA.fullmatch(r[field])), f"{field} missing or malformed")
    launcher = pinned_file(r["restricted_launcher"], ".exe")
    nvcc = pinned_file(r["nvcc"], ".exe")
    cl = pinned_file(r["cl"], ".exe")
    link = pinned_file(r["link"], ".exe")
    need((nvcc.name.lower(),cl.name.lower(),link.name.lower()) == ("nvcc.exe","cl.exe","link.exe"),
         "unexpected compiler executable identities")
    root = PureWindowsPath(r["staging_root"])
    output = PureWindowsPath(r["output_file"])
    lock = PureWindowsPath(r["owner_lock_path"])
    need(all(p.is_absolute() and re.fullmatch(r"[A-Za-z]:",p.drive) and ".." not in p.parts
             for p in (root,output,lock))
         and output.parent != root and output.name == ARGS[-1],
         "invalid staging, exclusion lock or unique output path")
    args = ARGS
    if r.get("dispatch") == DIRECT_DISPATCH:
        args = (ARGS[0], "-DSIDECAR_SM=120", *ARGS[1:])
        for field in ("launcher_bundle_sha256", "sdk_environment_sha256", "owner_lock_sha256"):
            need(bool(SHA.fullmatch(r.get(field, ""))), f"{field} missing or malformed")
        need(type(r.get("boot_epoch_unix")) is int and r["boot_epoch_unix"] > 0,
             "missing same-boot anchor")
        pinned_file(r["cpu_feed_reader"], ".exe")
    need(tuple(r["argv"]) == (str(nvcc), "--compiler-bindir",str(cl.parent),*args[:-1],str(output)),
         "command differs from the exact compile-only entry")
    need(launcher.name.lower() != nvcc.name.lower(), "compiler is not a restricted launcher")
    return r
