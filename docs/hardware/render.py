"""Render the public hardware ledger. Use --check in review or CI."""
import argparse
import json
import math
import statistics
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def table(data):
    seen = set()
    lines = [
        '# Hardware benchmark ledger', '',
        'Rates carry their own units and timing windows. Blank power and share fields mean the instrument did not provide that measurement. Source digests, settings, work counts and timing denominators are in [measurements.json](measurements.json).', '',
        '| Hardware | Workload | Outcome | Wall (s) | Measured rate | Mean board W | Peak observed °C |',
        '|---|---|---|---:|---|---:|---:|',
    ]
    comparisons = defaultdict(list)
    for r in data['records']:
        if r['id'] in seen or r['status'] not in {'pass','partial','stopped','blocked'}:
            raise ValueError(r['id'])
        seen.add(r['id'])
        rates = []
        for m in r['metrics']:
            if not math.isfinite(m['value']) or m['value'] < 0:
                raise ValueError(f"Invalid rate for {r['id']}")
            rates.append(f"{m['metric']} {m['value']:,.3f} {m['unit']}")
            key = (r['hardware'],r['scope'],r['backend'],r['source'],r['settings'],m['metric'],m['unit'])
            if r['status'] == 'pass':
                comparisons[key].append(m['value'])
        def display(key):
            v = r[key]
            return '—' if v is None else f'{v:,.2f}'
        lines.append(f"| {r['hardware']} | {r['scope']} | {r['status']} | {display('wall_seconds')} | {' · '.join(rates) or '—'} | {display('average_board_w')} | {display('peak_observed_temperature_c')} |")
    lines += ['', '## Interpretation', '',
              'See the dated [hardware inventory](inventory.md) for device counts, operating systems and pending qualification conditions.', '',
              '* Arithmetic fixture rates use timed blocks. Each card ran two orders of six batch sizes and six policies. Temperature is the highest captured value; the short arithmetic runs sampled too sparsely for sustained power or efficiency.',
              '* For native FP8, full-wall time includes search, proving, independent verification and drain. The verifier also had to reject a corrupted proof. The external current-PRL miner reports its own algorithm and units.',
              '* A stopped job remains in the record even when it produced zero completed work. Rate fields stay empty if the timing window never completed.',
              '', '## Repeat runs', '']
    repeated = [(k,v) for k,v in comparisons.items() if len(v)>1]
    if not repeated:
        lines.append('There is one qualified run per exact hardware, backend and settings combination. Cross-model pooling would conceal the different devices or workloads.')
    for key, values in repeated:
        lines.append(f"* {key[0]}, {key[1]}, {key[-2]} ({len(values)} runs) — median {statistics.median(values):,.3f}, range {min(values):,.3f}–{max(values):,.3f} {key[-1]}.")
    return '\n'.join(lines)+'\n'


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    target = HERE/'README.md'
    rendered = table(json.loads((HERE/'measurements.json').read_text()))
    if args.check:
        if target.read_text() != rendered:
            raise SystemExit('Regenerate docs/hardware/README.md with render.py')
    else:
        target.write_text(rendered)
