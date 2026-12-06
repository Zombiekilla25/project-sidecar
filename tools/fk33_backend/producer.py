"""Open dense Pearl V3 producer for full 4x8 tiles, K=2048 and rank 128."""
from dataclasses import dataclass
import hashlib
import struct

from blake3 import blake3

from canary import Work, transcript, uint256

ROWS, COLS, K, RANK = 4, 8, 2048, 128
LIMIT = 1 << 256
SHAPE = (ROWS, COLS, K, RANK)
CONFIG = bytes.fromhex("00080000800000000003000000000007000000000000000000000000000000000000000000000000000000000000000000000000")
FIXTURE_BITS = 0x1e010000
FIXTURE_SHARE_BITS = 0x1f00ffff


def digest(data, key=None):
    return blake3(data, key=key).digest() if key is not None else blake3(data).digest()


def compact_target(bits):
    if type(bits) is not int or not 0 < bits <= 0xffffffff:
        raise ValueError("invalid compact target")
    exponent, mantissa = bits >> 24, bits & 0xffffff
    shift = 8 * (exponent - 3)
    target = mantissa << shift if shift >= 0 else mantissa >> -shift
    if not exponent or mantissa & 0x800000 or not 0 < target < LIMIT:
        raise ValueError("invalid compact target")
    return target


def adjusted_target(base):
    # Dense V3 rank penalty factor h*w*(k/r)*128. Reject a share bound that does not fit.
    factor = ROWS * COLS * (K // RANK) * 128
    if type(base) is not int or not 0 < base <= (LIMIT - 1) // factor:
        raise ValueError("invalid or overflowing share target")
    return base * factor


def bind_root(root, dimension, side):
    salt = digest(b"pearl/cert-v3/noise-seed/" + side)
    return digest(root + struct.pack("<I", dimension) + bytes(28), salt)


def hash_noise(block, label, key, slot):
    words = [0] * 8
    words[slot] = block + 1
    return digest(struct.pack("<8i", *words) + label.ljust(32, b"\0"), key)


def noised_rows(signal, label, key):
    perm = []
    for i in range(K // 8):
        for (x,) in struct.iter_unpack("<I", hash_noise(i, label, key, 1)):
            positive = x & (RANK - 1)
            negative = positive ^ (1 + (((RANK - 1) * x) >> 32))
            perm.append((positive, negative))
    rows = []
    for row in range(len(signal) // K):
        uniform = tuple((b & 63) - 32 for i in range(RANK // 32)
                        for b in hash_noise(row * (RANK // 32) + i, label, key, 0))
        signed = memoryview(signal)[row*K:(row+1)*K].cast("b")
        rows.append([x + uniform[a] - uniform[b] for x, (a, b) in zip(signed, perm, strict=True)])
    return rows


@dataclass(frozen=True)
class DenseJob:
    header: bytes
    base_target: int
    job_id: str

    def __post_init__(self):
        if (type(self.header) is not bytes or len(self.header) != 76
                or not self.job_id or not self.job_id.isascii()
                or len(self.job_id) > 80 or any(not (c.isalnum() or c in "._-") for c in self.job_id)):
            raise ValueError("invalid dense job")
        compact_target(int.from_bytes(self.header[72:], "little"))
        adjusted_target(self.base_target)

    def identity(self):
        return hashlib.sha256(b"PEARL/V3/DENSE\0" + self.header + CONFIG
                              + self.base_target.to_bytes(32, "little")
                              + self.job_id.encode("ascii")).digest()


def proof_matrix(data, key, rows):
    leaves = tuple(data[i:i + 1024] for i in range(0, len(data), 1024))
    count = len(leaves)
    return (struct.pack("<Q", count)
            + b"".join(struct.pack("<Q", 1024) + leaf for leaf in leaves)
            + struct.pack(f"<{count + 2}Q", count, *range(count), count)
            + digest(data, key) + bytes(8)
            + struct.pack(f"<{rows + 1}Q", rows, *range(rows)))


@dataclass(frozen=True)
class DenseCandidate:
    job: DenseJob
    a: bytes
    bt: bytes

    def __post_init__(self):
        if (type(self.a) is not bytes or len(self.a) != ROWS * K
                or type(self.bt) is not bytes or len(self.bt) != COLS * K
                or any(not -64 <= x <= 64 for m in (self.a, self.bt) for x in memoryview(m).cast("b"))):
            raise ValueError("wrong INT7 signal size or range")

    def key(self):
        return digest(self.job.header + CONFIG)

    def work(self):
        key = self.key()
        b_seed = digest(key + bind_root(digest(self.bt, key), COLS, b"B"))
        a_seed = digest(b_seed + bind_root(digest(self.a, key), ROWS, b"A"))
        block = transcript(noised_rows(self.a, b"A_tensor", a_seed),
                           noised_rows(self.bt, b"B_tensor", b_seed), RANK)
        return Work(a_seed, block, adjusted_target(self.job.base_target).to_bytes(32, "little"))

    def proof(self):
        key = self.key()
        # All leaves are opened for this exact geometry; the Merkle sibling lists are empty.
        return struct.pack("<4Q", *SHAPE) + proof_matrix(self.a, key, ROWS) + proof_matrix(self.bt, key, COLS) + b"\0"


def inspect_proof(job, proof):
    """Parse and verify a full-tile V3 PlainProof, including both roots and its target."""
    if type(proof) is not bytes or len(proof) != 25233:
        raise ValueError("unexpected complete-tile PlainProof size")
    pos = 0

    def take(n):
        nonlocal pos
        result = proof[pos:pos+n]
        pos += n
        if len(result) != n:
            raise ValueError("truncated PlainProof")
        return result

    def number():
        return struct.unpack("<Q", take(8))[0]

    if tuple(number() for _ in range(4)) != SHAPE:
        raise ValueError("wrong complete-tile proof geometry")
    key = digest(job.header + CONFIG)
    matrices = []
    for rows in (ROWS, COLS):
        size = rows * K // 1024
        if number() != size:
            raise ValueError("incomplete leaf data")
        leaves = []
        for ix in range(size):
            if number() != 1024:
                raise ValueError("unexpected leaf length")
            leaves.append(take(1024))
        if number() != size or [number() for _ in range(size)] != list(range(size)) or number() != size:
            raise ValueError("noncanonical leaf coverage")
        data = b"".join(leaves)
        if take(32) != digest(data, key) or number() != 0:
            raise ValueError("invalid matrix root or unexpected siblings")
        if number() != rows or [number() for _ in range(rows)] != list(range(rows)):
            raise ValueError("wrong selected rows")
        matrices.append(data)
    if take(1) != b"\0" or pos != len(proof):
        raise ValueError("dense proof has an invalid tail")
    work = DenseCandidate(job, *matrices).work()
    if uint256(digest(work.transcript, work.key)) > uint256(work.target):
        raise ValueError("proof does not meet the job's inclusive share target")
    return work


def fixture(bits=FIXTURE_SHARE_BITS):
    # Fully synthetic header and operand seed. This header cannot identify a live pool job.
    def signal(label, size):
        return bytes(((x & 127) - 64) & 255 for x in hashlib.shake_256(label).digest(size))
    header = (struct.pack("<I", 1) + hashlib.sha256(b"sidecar/synthetic/previous/v1").digest()
              + hashlib.sha256(b"sidecar/synthetic/merkle/v1").digest()
              + struct.pack("<II", 1234567890, FIXTURE_BITS))
    job = DenseJob(header, compact_target(bits), "sidecar-synthetic-v3")
    return DenseCandidate(job, signal(b"sidecar/public/synthetic/A/v1", ROWS*K),
                          signal(b"sidecar/public/synthetic/B/v1", COLS*K))
