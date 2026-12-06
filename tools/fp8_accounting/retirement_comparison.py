"""Summarize a verified score plus timed worker retirements for one live arm."""
import argparse
import json
from pathlib import Path
from statistics import median

from stages import rows, summarize


def power_quality(coverage_fraction, intervals):
    """The guard sleeps one second between samples, in addition to collection time."""
    if not intervals or min(intervals)<=0:
        raise ValueError('missing or unordered board samples')
    cadence = median(intervals)
    # Both relative and absolute limits matter when the entire series is sparse.
    usable = coverage_fraction >= 0.99 and max(intervals) <= min(5.0, 3 * cadence)
    return cadence, usable


def report(run, score):
    meter = rows(run / 'meter.jsonl')
    start, = [event for event in meter if event['event'] == 'start']
    receipts = {event['data']['plain_proof_sha256']: event for event in meter
                if event['event'] == 'receipt' and event['counts'].get('winner')}
    identities = [event for event in meter if event['event'] == 'runtime_identity']
    configurations = {(e['module'], e['native'], e['threads'], e['retain_late']) for e in identities}
    if len(configurations) != 1:
        raise ValueError('missing or conflicting runtime identity')
    runtime, native, threads, enabled = configurations.pop()
    stats = json.loads((run / 'statistics.json').read_bytes())
    settled = json.loads((score / 'LIVE_SCORE.json').read_bytes())
    unresolved = json.loads((score / 'unresolved.json').read_bytes())

    retired = []
    proof_times = []
    submit_times = []
    witness = grace = pending_restart = None
    for event in rows(run / 'miner.log'):
        kind = event['event']
        if kind == 'cuda_trace_validated':
            witness = event['plain_proof_sha256']
            pending_restart = grace = None
        elif kind == 'retirement_grace':
            if not enabled or witness not in receipts or grace is not None:
                raise ValueError('unexpected retirement grace')
            if event['generation'] != receipts[witness]['data']['pool_generation']:
                raise ValueError('retirement generation mismatch')
            grace = event
        elif kind == 'stale' and event['reason'] == 'challenge_retired_during_proof':
            receipt = receipts[witness]
            pending_restart = dict(generation=receipt['data']['pool_generation'],
                                   scored=start['score_start'] <= receipt['start'] < start['score_end'],
                                   grace=grace, restart_s=None)
            retired.append(pending_restart)
            witness = grace = None
        elif kind == 'retirement_restart':
            if (pending_restart is None or pending_restart['restart_s'] is not None or
                    event['generation'] != pending_restart['generation'] or
                    (pending_restart['grace'] and pending_restart['grace']['reused'])):
                raise ValueError('unmatched worker restart')
            pending_restart['restart_s'] = event['duration_s']
        elif kind in ('share_accepted', 'share_rejected', 'share_unknown', 'share_stale'):
            # The reconciler owns unknown-send attribution. Do not infer timing from log order.
            known = event.get('plain_proof_sha256')
            if known is not None and 'prove_ms' in event:
                launch = receipts[known]['start']
                if start['score_start'] <= launch < start['score_end']:
                    proof_times.append(event['prove_ms']/1000)
                    submit_times.append(event['submit_ms']/1000)
            witness = grace = None
    if sum(r['restart_s'] is not None for r in retired) != stats['counters'].get('cancelled_proofs', 0):
        raise ValueError('worker restart census mismatch')
    scored = [r for r in retired if r['scored']]
    waits = [r['grace'] for r in scored if r['grace'] is not None]
    drain, = [e for e in meter if e['event']=='drain']
    stamps = [e['monotonic'] for e in rows(run/'telemetry.jsonl')]
    intervals = [b-a for a,b in zip(stamps,stamps[1:]) if b>start['score_start'] and a<drain['t']]
    if abs(max(intervals)-settled['max_gap_s'])>1e-6:
        raise ValueError('telemetry interval and scorer disagree')
    coverage=settled['coverage_s']/settled['wall_including_drain_s']
    cadence, power_ok = power_quality(coverage, intervals)
    return dict(runtime_sha256=runtime, native_sha256=native, rayon_threads=threads,
                grace_enabled=enabled, wall_s=settled['wall_including_drain_s'],
                eligible_tickets=settled['scored_eligible_tickets'], eligible_work=settled['scored_work'],
                eligible_hps=settled['full_wall_effective_hps'],
                accepted_expected_work=settled['scored_accepted_work'],
                accepted_expected_work_per_s=settled['private_pool_accepted_expected_work_per_s'],
                scored_outcomes=settled['scored_acknowledgments'], scored_retirements=len(scored),
                unresolved_run=len(unresolved['run_unknown']), receipt_rows_without_ack=len(unresolved['uncredited_receipts']),
                scored_restarts=summarize([r['restart_s'] for r in scored if r['restart_s'] is not None]),
                scored_grace=summarize([e['wait_s'] for e in waits]), scored_grace_reuses=sum(e['reused'] for e in waits),
                all_run_proof_timeouts=stats['counters'].get('proof_timeouts', 0),
                all_run_retirements=len(retired), all_run_grace_reuses=sum(bool(r['grace'] and r['grace']['reused']) for r in retired),
                scored_submitted_proof_s=summarize(proof_times), scored_submit_s=summarize(submit_times),
                run_proof_including_restart_s=stats['seconds']['prove'],
                board_mean_w=settled['board_mean_w'] if power_ok else None,
                board_coverage_s=settled['coverage_s'], board_coverage_fraction=coverage,
                board_median_period_s=cadence, board_max_gap_s=settled['max_gap_s'],
                peak_gpu_c=settled['scored_peak_gpu_c'],
                peak_cpu_c=settled['scored_peak_cpu_c'], scored_cpu_s=settled['scored_cpu_seconds'],
                peak_sampled_cgroup_bytes=settled['scored_max_rss_cgroup_bytes'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('run', type=Path)
    parser.add_argument('score', type=Path)
    args = parser.parse_args()
    print(json.dumps(report(args.run, args.score), indent=2))
