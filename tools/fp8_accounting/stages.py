"""Time serial proof attempts using the witness and the original launch cohort.

Input is the retained diagnostic meter, terminal statistics and matching miner log.
Whole-second log times give intervals, not exact times, for retired attempts.
"""
import argparse
import json
from collections import Counter
from datetime import datetime
from pathlib import Path
from statistics import median


def rows(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line.startswith('{')]


def summarize(values):
    return dict(count=len(values), sum_s=sum(values), median_s=median(values) if values else None)


def analyze(run):
    meter = rows(run / 'meter.jsonl')
    start, = (e for e in meter if e['event'] == 'start')
    candidates = {e['data']['plain_proof_sha256']: e for e in meter
                  if e['event'] == 'receipt' and e['counts'].get('winner')}
    stats = json.loads((run / 'statistics.json').read_text())
    samples = stats['counters']
    attempts = []
    started = witness = None
    cold = True
    waits = Counter()
    for event in rows(run / 'miner.log'):
        kind = event['event']
        if kind == 'statistics' and event['state'] == 'waiting':
            waits[event.get('waiting_reason')] += 1
        if kind == 'cuda_trace_validated':
            if witness is not None:
                raise ValueError('overlapping candidates')
            witness = event['plain_proof_sha256']
        if kind == 'proving':
            if witness not in candidates or started is not None:
                raise ValueError('no unique launching witness')
            started = datetime.fromisoformat(event['timestamp'])
        if kind not in ('stale', 'share_accepted', 'share_rejected'):
            continue
        if started is None:
            raise ValueError('no active proof')
        retired = kind == 'stale'
        if retired and event['reason'] != 'challenge_retired_during_proof':
            raise ValueError('unexpected stale stage')
        if not retired and event['plain_proof_sha256'] != witness:
            raise ValueError('submitted witness differs from launching witness')
        launch = candidates[witness]['start']
        scored = start['score_start'] <= launch < start['score_end']
        span = (datetime.fromisoformat(event['timestamp']) - started).total_seconds()
        attempts.append(dict(scored=scored, outcome=kind, first_since_start_or_restart=cold,
                             prove_s=None if retired else event['prove_ms']/1000,
                             submit_s=None if retired else event['submit_ms']/1000,
                             retire_span_s=span if retired else None))
        started = witness = None
        cold = retired

    if (started is not None or witness is not None or len(attempts) != samples['prove_samples']
            or len(candidates) != len(attempts)
            or sum(a['outcome']=='stale' for a in attempts) != samples['cancelled_proofs']):
        raise ValueError('incomplete proof census')
    complete = [a for a in attempts if a['prove_s'] is not None]
    scored = [a for a in attempts if a['scored']]
    retired = [a['retire_span_s'] for a in scored if a['outcome']=='stale']
    timings = stats['seconds']
    return dict(all_attempts=len(attempts), full_run_stage_seconds=timings,
                all_submitted_proof_seconds=summarize([a['prove_s'] for a in complete]),
                all_retired_including_restart_s=timings['prove']-sum(a['prove_s'] for a in complete),
                rounding_error_bound_s=0.0005*len(complete),
                scored_outcomes=Counter(a['outcome'] for a in scored),
                scored_submitted_proof_seconds=summarize([a['prove_s'] for a in scored if a['prove_s'] is not None]),
                scored_submit_seconds=summarize([a['submit_s'] for a in scored if a['submit_s'] is not None]),
                scored_first_since_worker_start_seconds=summarize([a['prove_s'] for a in scored if a['first_since_start_or_restart'] and a['prove_s'] is not None]),
                scored_later_proof_seconds=summarize([a['prove_s'] for a in scored if not a['first_since_start_or_restart'] and a['prove_s'] is not None]),
                scored_retirement_until_notice_bounds_s=[sum(max(0, t-1) for t in retired),sum(t+1 for t in retired)],
                all_run_wait_reason_snapshot_counts=waits,
                all_run_idle_expirations=samples['idle_expirations'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('run', type=Path)
    print(json.dumps(analyze(parser.parse_args().run), indent=2))
