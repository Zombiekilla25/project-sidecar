"""Generate a public synthetic case or execute one admitted static V3 job."""
import argparse
import hashlib
import json
from pathlib import Path

from backend import execute, simulated_receipt
from link import native, simulated
from producer import DenseCandidate, DenseJob, FIXTURE_BITS, fixture

SYNTHETIC_PROOF = "06ed556179aad1def1a7eaf4822d7babfb5721e8c6176ddce3ead032d3c26334"


def load_job(path):
    with path.open("rb") as stream:
        raw = stream.read(64001)
    if len(raw) > 64000:
        raise ValueError("job export exceeds fixed dense profile")
    data = json.loads(raw)
    if set(data) != {"header_hex", "base_target_hex", "job_id", "a_hex", "bt_hex", "generation"}:
        raise ValueError("unexpected producer export fields")
    if (len(data["header_hex"]) != 152 or len(data["base_target_hex"]) != 64
            or len(data["a_hex"]) != 16384 or len(data["bt_hex"]) != 32768
            or type(data["generation"]) is not int or not 0 < data["generation"] < 1 << 64):
        raise ValueError("producer export is outside the exact dense V3 profile")
    job = DenseJob(bytes.fromhex(data["header_hex"]), int(data["base_target_hex"], 16), data["job_id"])
    return DenseCandidate(job, bytes.fromhex(data["a_hex"]), bytes.fromhex(data["bt_hex"])), data["generation"]


def write_outputs(out, result):
    if result.wire is not None:
        (out / "plainproof.bin").write_bytes(result.proof)
        (out / "submission-draft.raw").write_bytes(result.wire)


def main():
    cli = argparse.ArgumentParser()
    sub = cli.add_subparsers(dest="mode", required=True)
    smoke = sub.add_parser("offline")
    smoke.add_argument("simulator", type=Path)
    smoke.add_argument("output", type=Path)
    card = sub.add_parser("native")
    for name in ("bridge", "permit", "job", "output"):
        card.add_argument(name, type=Path)
    card.add_argument("permit_sha256")
    args = cli.parse_args()
    args.output.mkdir(mode=0o700)
    if args.mode == "offline":
        with simulated(args.simulator) as scan:
            missed = execute(scan, fixture(FIXTURE_BITS), 1)
        if missed.proof is not None:
            raise ValueError("synthetic network-target miss unexpectedly passed")
        case = fixture()
        with simulated(args.simulator) as scan:
            result = execute(scan, case, 2)
        if result.proof is None or hashlib.sha256(result.proof).hexdigest() != SYNTHETIC_PROOF:
            raise ValueError("synthetic proof changed")
        (args.output / "REPLAY.json").write_text(json.dumps(simulated_receipt(result, case.job), sort_keys=True) + "\n")
        write_outputs(args.output, result)
        print("FK33_OFFLINE_PASS native_frames=2 network_target_miss=1 fixture_hit=1 plainproof=PASS wire_encoding=PASS pool_sends=0")
    else:
        case, generation = load_job(args.job)
        with native(args.bridge, args.permit, args.permit_sha256, case.job.identity(), generation) as scan:
            result = execute(scan, case, generation)
        write_outputs(args.output, result)
        print("FK33_NATIVE_CLOSED result=" + ("miss" if result.proof is None else "verified-proof-draft"))


if __name__ == "__main__":
    main()
