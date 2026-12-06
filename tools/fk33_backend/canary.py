"""Exact dense V3 offload seam. This module does not open devices or pool connections."""
from dataclasses import dataclass
import struct

REQUEST = struct.Struct("<QQ32s64s32s")
RESPONSE = struct.Struct("<QQ32sB7s")
MAX_ID = (1 << 64) - 1


def uint256(data):
    return int.from_bytes(data, "little")


@dataclass(frozen=True)
class Work:
    # The producer is the pinned Pearl implementation. It retains the witness
    # needed to reproduce these inputs and construct a PlainProof on a hit.
    key: bytes
    transcript: bytes
    target: bytes

    def __post_init__(self):
        for value, size in ((self.key, 32), (self.transcript, 64), (self.target, 32)):
            if type(value) is not bytes or len(value) != size:
                raise ValueError("invalid canonical Pearl work field")


@dataclass(frozen=True)
class VerifiedHit:
    generation: int
    sequence: int
    work: Work
    digest: bytes


class Session:
    """Single outstanding request. Install/poll/cancel on one serialized event loop."""

    def __init__(self, keyed_hash):
        self.keyed_hash = keyed_hash
        self.generation = 0
        self.sequence = 0
        self.pending = None
        self.verified = None
        self.active = False

    def install(self, generation):
        if type(generation) is not int or not self.generation < generation <= MAX_ID:
            raise ValueError("generation must strictly increase")
        self.generation = generation
        self.pending = None
        self.verified = None
        self.active = True

    def cancel(self):
        self.pending = None
        self.verified = None
        self.active = False

    def request(self, work):
        if not self.active or self.pending is not None:
            raise ValueError("no active generation or request already pending")
        if not isinstance(work, Work):
            raise ValueError("canonical V3 work required")
        if self.sequence == MAX_ID:
            raise ValueError("sequence exhausted")
        self.sequence += 1
        self.verified = None
        self.pending = work
        return REQUEST.pack(self.generation, self.sequence, work.key, work.transcript, work.target)

    def verify(self, raw):
        if type(raw) is not bytes or len(raw) != RESPONSE.size:
            raise ValueError("malformed reply")
        generation, sequence, digest, hit, reserved = RESPONSE.unpack(raw)
        if not self.active or self.pending is None or (generation, sequence) != (self.generation, self.sequence):
            raise ValueError("stale or unexpected reply")
        work, self.pending = self.pending, None
        expected = self.keyed_hash(work.key, work.transcript)
        if type(expected) is not bytes or len(expected) != 32:
            raise ValueError("host verifier unavailable")
        if reserved != bytes(7) or digest != expected or hit != (uint256(expected) <= uint256(work.target)):
            raise ValueError("digest, target verdict or reserved bytes disagree")
        self.verified = VerifiedHit(generation, sequence, work, digest) if hit else None
        return self.verified

    def check_current(self, hit):
        # Call immediately before passing an independently verified proof
        # to the transport's serial, one-use submit ledger.
        if (
            hit is None or hit is not self.verified
            or not self.active
            or (hit.generation, hit.sequence) != (self.generation, self.sequence)
        ):
            raise ValueError("verified result no longer current")

    def prepare_proof(self, hit, proof, inspect):
        """Accept one locally verified proof for this exact hit and current job.

        inspect(proof) must independently verify the stock V3 proof under the
        same job and return the work re-extracted from that proof. Transport
        owns live job identity and its durable one-use submission ledger.
        """
        self.check_current(hit)
        if type(proof) is not bytes or not proof or inspect(proof) != hit.work:
            raise ValueError("proof did not verify for the exact candidate")
        self.check_current(hit)  # proof verification may cross a job transition
        self.verified = None
        return proof


def transcript(noised_a, noised_bt, rank):
    """Generate the dense V3 16-word block from selected, already noised rows/columns."""
    if not noised_a or not noised_bt or type(rank) is not int or rank <= 0:
        raise ValueError("empty tile or invalid rank")
    k = len(noised_a[0])
    if not k or k % rank or any(len(row) != k for row in (*noised_a, *noised_bt)):
        raise ValueError("invalid dot-product dimensions")
    mask = 0xffffffff
    words = [0] * 16
    accum = [[0] * len(noised_bt) for _ in noised_a]
    for start in range(0, k, rank):
        tile_xor = 0
        for row_a, row_accum in zip(noised_a, accum):
            for j, row_b in enumerate(noised_bt):
                products = sum(row_a[i] * row_b[i] for i in range(start, start + rank))
                row_accum[j] = (row_accum[j] + products) & mask
                tile_xor ^= row_accum[j]
        index = (start // rank) % 16
        word = words[index]
        words[index] = (((word << 13) | (word >> 19)) & mask) ^ tile_xor
    return struct.pack("<16I", *words)
