"""One isolated Pearl V3 job, with pluggable simulated or native PHK USER scans."""
from dataclasses import dataclass
import base64
import gzip
import hashlib
import json
from typing import Optional

from native_client import NativeCanary, PhkMailbox
from producer import DenseCandidate, digest, inspect_proof


def encode_submission(job, proof):
    return (json.dumps({"id": 4, "method": "mining.submit",
                        "params": {"job_id": job.job_id,
                                   "plain_proof": base64.b64encode(gzip.compress(proof, mtime=0)).decode("ascii")}},
                       separators=(",", ":")) + "\n").encode("ascii")


@dataclass(frozen=True)
class BackendResult:
    job_sha256: str
    generation: int
    proof: Optional[bytes]
    wire: Optional[bytes]


def execute(scan, candidate: DenseCandidate, generation: int):
    card = NativeCanary(PhkMailbox(scan), lambda key, block: digest(block, key))
    job = candidate.job
    card.open_job(generation, job.identity())
    card.put(candidate.work())
    hit = card.take()
    if hit is None:
        return BackendResult(job.identity().hex(), generation, None, None)
    if card.job_digest != job.identity():
        raise ValueError("proof job no longer matches the opened generation")
    proof = card.host.prepare_proof(hit, candidate.proof(), lambda raw: inspect_proof(job, raw))
    return BackendResult(job.identity().hex(), generation, proof, encode_submission(job, proof))


def simulated_receipt(result, job):
    if result.job_sha256 != job.identity().hex() or result.wire is None or result.proof is None:
        raise ValueError("offline receipt job or proof missing")
    request = json.loads(result.wire)
    if request["id"] != 4 or request["method"] != "mining.submit":
        raise ValueError("invalid offline submission request")
    params = request["params"]
    proof = gzip.decompress(base64.b64decode(params["plain_proof"], validate=True))
    if params["job_id"] != job.job_id or proof != result.proof:
        raise ValueError("submission encoding lost job or proof identity")
    inspect_proof(job, proof)
    return {"scope": "offline-only", "request_id": 4, "generation": result.generation,
            "job_sha256": result.job_sha256, "wire_sha256": hashlib.sha256(result.wire).hexdigest(),
            "proof_sha256": hashlib.sha256(result.proof).hexdigest(), "submitted_to_pool": False}
