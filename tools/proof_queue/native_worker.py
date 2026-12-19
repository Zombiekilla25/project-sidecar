"""One local Linux dense-FP8 proof stage. Load only operator-pinned native modules."""
import argparse
import base64
import hashlib
import fcntl
import shutil
from importlib.machinery import ExtensionFileLoader
from importlib.util import module_from_spec, spec_from_loader
import json
import os
from pathlib import Path
import struct
import sys


def sha(data):
    return hashlib.sha256(data).hexdigest()


# Keep descriptor names unique for the lifetime of dlopen's handles.
_images = []


def load_extension(name, file, expected):
    """Load the verified immutable bytes and check the actual executable mapping."""
    path = Path(file)
    if not path.is_absolute():
        raise ValueError("extension path must be absolute")
    fd = os.memfd_create(name, os.MFD_ALLOW_SEALING | os.MFD_CLOEXEC)
    image = os.fdopen(fd, 'w+b')
    try:
        with path.open('rb') as source:
            shutil.copyfileobj(source, image)
        image.flush()
        fcntl.fcntl(fd, fcntl.F_ADD_SEALS, fcntl.F_SEAL_WRITE | fcntl.F_SEAL_GROW |
                    fcntl.F_SEAL_SHRINK | fcntl.F_SEAL_SEAL)
        image.seek(0)
        if hashlib.file_digest(image, 'sha256').hexdigest() != expected:
            raise ValueError("native module digest differs")
        identity = os.fstat(fd)
        loader = ExtensionFileLoader(name, f'/proc/self/fd/{fd}')
        module = module_from_spec(spec_from_loader(name, loader))
        loader.exec_module(module)
        for line in Path('/proc/self/maps').read_text().splitlines():
            _, perms, _, device, inode, *_ = line.split(maxsplit=5)
            major, minor = (int(n, 16) for n in device.split(':'))
            if 'x' in perms and int(inode) == identity.st_ino and os.makedev(major, minor) == identity.st_dev:
                _images.append(image)
                return module
        raise ValueError("verified module has no matching executable mapping")
    finally:
        if image not in _images:
            image.close()


def dense_statement_prefix(witness, raw, header, blake3):
    """Match PublicParams::to_bytes through both selected tile bases.

    The remaining 32 bytes are the jackpot digest checked by verify_share.
    The stock plaintext verifier authenticates the openings before this comparison.
    """
    ancestor = bytes(witness.ancestor_header.to_bytes())
    job_size, = struct.unpack_from('<Q', raw)
    # JobParams::to_wire_bytes includes the 108-byte ancestor, 19-byte B
    # parameters and 9-byte A parameters for dense V4.
    if witness.moe is not None or job_size != 136 or raw[8:116] != ancestor:
        raise ValueError("expected canonical dense FP8 job")
    job = raw[8:8 + job_size]
    def operand_hash(side, message, values, scales):
        label = blake3(b'pearl/v4/FP8/key-' + side).digest()
        key = blake3(message, key=label).digest()
        return blake3(bytes(values.root) + bytes(scales.root), key=key).digest()
    b = operand_hash(b'B', ancestor, witness.values_b, witness.scales_b)
    a = operand_hash(b'A', header, witness.values_a, witness.scales_a)
    tiles = struct.pack('<II', witness.values_a.row_indices[0], witness.values_b.row_indices[0])
    return job[:127] + b + job[127:] + a + tiles


def perform(args, request):
    native = load_extension('pearl_mining', args.library, args.sha256)
    scope = request['scope']
    raw = base64.b64decode(request['witness'], validate=True)
    header = base64.b64decode(request['header'], validate=True)
    if (request['cert_version'] != 4 or sha(raw) != request['witness_sha256']
            or sha(header) != scope['header_sha256'] or len(header) != 76
            or int.from_bytes(header[-4:], 'little') != scope['block_bits']):
        raise ValueError("job header, difficulty or input digest differs")
    witness = native.PlainProofV4.from_bytes(raw)
    ancestors = list(witness.ancestor_chain)
    encoded = [base64.b64encode(h.to_bytes()).decode('ascii') for h in ancestors]
    if sha(json.dumps(encoded, separators=(',', ':')).encode()) != scope['ancestors_sha256']:
        raise ValueError("job ancestor chain differs")
    h = native.IncompleteBlockHeader.from_bytes(header)
    passed, _ = native.verify_plain_proof_v4(h, witness, scope['share_bits'])
    if not passed or witness.moe is not None:
        raise ValueError("dense plaintext share verification failed")
    reply = dict(task=request['task'], artifact=args.sha256)
    if args.role == 'produce':
        prover = native.Fp8Prover.setup(witness.common.device)
        public, proof = prover.prove(h, witness)
        reply.update(public=base64.b64encode(public).decode(), proof=base64.b64encode(proof).decode())
    else:
        blake = load_extension('blake3', args.blake3, args.blake3_sha256)
        public, proof = (base64.b64decode(request[k], validate=True) for k in ('public', 'proof'))
        prefix = dense_statement_prefix(witness, raw, header, blake.blake3)
        if len(public) != len(prefix) + 32 or public[:-32] != prefix:
            raise ValueError("certificate statement differs from the queued witness")
        verifier = native.Fp8Verifier.generate(public)
        verifier.verify_share(h, ancestors, public, proof, scope['share_bits'])
        reply.update(verified=True, witness_sha256=sha(raw), public_sha256=sha(public), proof_sha256=sha(proof))
    return reply


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('role', choices=('produce', 'verify'))
    parser.add_argument('library')
    parser.add_argument('sha256')
    parser.add_argument('--threads', type=int, choices=range(1, 9), required=True)
    parser.add_argument('--blake3')
    parser.add_argument('--blake3-sha256')
    args = parser.parse_args()
    os.environ['RAYON_NUM_THREADS'] = str(args.threads)
    raw = sys.stdin.buffer.read(6 * 1024 * 1024 + 1)
    if len(raw) > 6 * 1024 * 1024:
        raise ValueError("oversize frame")
    print(json.dumps(perform(args, json.loads(raw))))


if __name__ == '__main__':
    main()
