"""Deterministic subprocess fixture. No real proof routines or network imports."""
import base64
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
import time

role, artifact, mode, pidfile = sys.argv[1:]
req = json.load(sys.stdin)
Path(pidfile).write_text(str(os.getpid()))
if mode == 'slow':
    time.sleep(3)
if mode == 'oversize':
    sys.stdout.buffer.write(b'!' * (6 * 1024 * 1024 + 1))
    raise SystemExit(0)
if mode == 'die':
    raise SystemExit(12)

def sha(data):
    return sha256(data).hexdigest()

header, witness = [base64.b64decode(req[key]) for key in ('header', 'witness')]
bits = req['scope']['share_bits'].to_bytes(4, 'little')
expected_public = sha256(header + bits).digest()
expected_proof = sha256(witness + expected_public).digest()
reply = {'task': req['task'] if mode != 'wrong-task' else 'foreign-task', 'artifact': artifact}
if role == 'produce':
    if mode == 'corrupt':
        expected_proof = b'corrupt'
    reply.update(public=base64.b64encode(expected_public).decode(), proof=base64.b64encode(expected_proof).decode())
else:
    public, proof = [base64.b64decode(req[key]) for key in ('public', 'proof')]
    reply.update(witness_sha256=sha(witness), public_sha256=sha(public), proof_sha256=sha(proof),
                 verified=(public, proof) == (expected_public, expected_proof))
    if mode == 'wrong-digest':
        reply['proof_sha256'] = '0' * 64
print(json.dumps(reply))
