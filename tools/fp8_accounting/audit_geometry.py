"""Cross-check one sealed private Testnet2 score with pinned upstream geometry and wire data."""
import argparse
import ast
from collections import Counter
from dataclasses import dataclass
from enum import Enum
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import sqlite3
import struct

CONFIG_SHA = '1b446df15fd422a66705d8f189dcac729e021113590037a5baab8df8b05c3f77'
SPACE = 1 << 256


class Device(Enum):
    HOPPER = 1
    BLACKWELL = 2


def upstream_geometry(config):
    """Load just the pinned pure geometry definitions. No vLLM, model, device or kernel."""
    source = config.read_bytes()
    if sha256(source).hexdigest() != CONFIG_SHA:
        raise ValueError('unexpected upstream mining_config.py')
    functions = {'_require_int', '_committed_tiles', 'select_tile', 'lottery_hashes_per_matmul',
                 'effective_work_per_matmul', 'LotteryTileSpec'}
    constants = {'TILE_ROWS', 'TILE_COLS', '_VERIFIER_MIN_K', '_VERIFIER_MAX_K',
                 '_VERIFIER_TILE_MAX_K', '_K_ALIGNMENT', '_VERIFIER_MAX_DIM',
                 'DEFAULT_TILE', 'TALL_TILE', 'SMALL_TILE'}
    tree = ast.parse(source)
    tree.body = [s for s in tree.body if
                 (isinstance(s, (ast.FunctionDef, ast.ClassDef)) and s.name in functions)
                 or (isinstance(s, ast.Assign) and isinstance(s.targets[0], ast.Name)
                     and s.targets[0].id in constants)]
    ns = {'dataclass': dataclass, 'Device': Device}
    exec(compile(tree, str(config), 'exec'), ns)
    result = {}
    for device in Device:
        if ns['select_tile'](16, 1024, device=device) is not None:
            raise ValueError('unexpected official tile for 16 columns')
        try:
            ns['effective_work_per_matmul'](16, 16, 1024, device=device)
        except ValueError as error:
            if 'refusing to credit work' not in str(error):
                raise
        else:
            raise ValueError('ineligible official launch received credit')
        result[device.name] = {
            'official_dense_16x16x1024': 'refused',
            'official_dense_64x128x1024': ns['effective_work_per_matmul'](64, 128, 1024, device=device),
            'explicit_private_16x16_tiles_in_16x16':
                ns['lottery_hashes_per_matmul'](16, 16, ns['LotteryTileSpec'](16, 16)),
        }
    return result


def receipt_weight(header, wire, bits):
    if len(header) != 76 or len(wire) < 285:
        raise ValueError('invalid receipt lengths')
    version, header_hash, count = struct.unpack_from('<I32sI', wire)
    public = wire[40:280]
    def double_hash(data):
        return sha256(sha256(data).digest()).digest()
    if (version, count) != (4, 240) or double_hash(header+double_hash(wire[:4]+public)) != header_hash:
        raise ValueError('unbound certificate')
    proof_bytes, = struct.unpack_from('<I', wire, 280)
    end = 284 + proof_bytes
    if not 0 < proof_bytes <= 62000 or end >= len(wire) or wire[end] > 3 or len(wire) != end+1+108*wire[end]:
        raise ValueError('incomplete V4 wire proof or ancestor encoding')
    k, rank, quant, device = struct.unpack_from('<IHBB', public, 108)
    n, _, w = struct.unpack_from('<IBI', public, 116)
    experts, = struct.unpack_from('<H', public, 125)
    m, _, h = struct.unpack_from('<IBI', public, 159)
    if (m,n,k,h,w,rank,quant,device,experts) != (16,16,1024,16,16,32,0,1,0):
        raise ValueError('unqualified wire geometry')
    exp, mantissa = bits >> 24, bits & 0xffffff
    if not 1 <= exp <= 32 or not 0 < mantissa < 0x800000:
        raise ValueError('invalid compact target in this campaign')
    shift = 8 * (exp-3)
    target = mantissa << shift if shift >= 0 else mantissa >> -shift
    work = h*w*k
    bound = min(SPACE-1, target*work)
    if int.from_bytes(public[-32:],'little') > bound:
        raise ValueError('ticket exceeds durable assigned target')
    return work, Fraction(work*SPACE, bound+1)


def audit(folder, config):
    outputs = upstream_geometry(config)
    read = lambda name: json.loads((folder/name).read_bytes())
    score = read('score/LIVE_SCORE.json')
    joins = read('score/accepted-joins.json')
    seen = set()
    wire_work = set()
    credit = Fraction()
    counts = Counter()
    # Both inputs are closed, snapshot-backed SQLite files from the original run.
    def connect(name):
        path = (folder/name).resolve(strict=True)
        return sqlite3.connect(path.as_uri()+'?mode=ro&immutable=1', uri=True)
    before, after = connect('before.sqlite3'), connect('after.sqlite3')
    try:
        for entry in joins:
            key = entry['wire']
            if key in seen or before.execute('SELECT 1 FROM accepted WHERE wire_sha=?',(key,)).fetchone():
                raise ValueError('duplicate or preexisting receipt')
            seen.add(key)
            row = after.execute('SELECT job,height,share_bits,header,wire FROM accepted WHERE wire_sha=?',(key,)).fetchone()
            if row is None:
                raise ValueError('missing peer receipt')
            job,height,bits,header,wire = row
            if (sha256(wire).hexdigest(),job,height,bits) != (key,entry['job'],entry['height'],int(entry['bits'],16)):
                raise ValueError('peer and sender binding differ')
            work, weight = receipt_weight(header,wire,bits)
            wire_work.add(work)
            counts[entry['cohort']] += 1
            if entry['cohort'] == 'scored':
                credit += weight
    finally:
        before.close()
        after.close()
    if wire_work != {score['ticket_work']} or float(credit) != score['scored_accepted_work']:
        raise ValueError('live score and independent wire arithmetic disagree')
    eligible = score['cohort_counts'].get('winner',0)+score['cohort_counts'].get('eligible_miss',0)
    work = eligible*score['ticket_work']
    if work != score['scored_work'] or counts['scored'] != score['scored_acknowledgments'].get('share_accepted',0):
        raise ValueError('eligible ticket or acknowledgment count differs')
    wall = score['wall_including_drain_s']
    return dict(upstream=outputs, verified_durable_receipts=dict(counts), private_work_per_ticket=wire_work.pop(),
                eligible_completed_tickets=eligible, eligible_work=work, wall_s=wall,
                eligible_work_s=work/wall, expected_accepted_work_s=float(credit)/wall)


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('arm',type=Path)
    parser.add_argument('upstream_config',type=Path)
    args=parser.parse_args()
    print(json.dumps(audit(args.arm,args.upstream_config),indent=2))
