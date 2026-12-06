"""Join the scored search cohort with authoritative private Testnet2 receipts."""
import collections,datetime,hashlib,json,statistics,sys
from pathlib import Path
from fractions import Fraction
import argparse
from submissions import reconcile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('run', type=Path)
parser.add_argument('output', type=Path)
parser.add_argument('verifier_tools', type=Path)
args = parser.parse_args()
if not __debug__:
    parser.error("integrity checks require an ordinary Python interpreter without -O")
base = args.run
root = args.output
root.mkdir(exist_ok=False)
helper = args.verifier_tools / 'v4_work_report.py'
if hashlib.sha256(helper.read_bytes()).hexdigest() != 'ddd5f0340bab4106b35c0d209fc6ee0d30ab8393ffd389dd2c0e95ff9856b534':
    parser.error("V4 receipt decoder differs from the qualified source")
sys.path.insert(0, str(args.verifier_tools.resolve()))
from v4_work_report import certificate,ledger,work_credit
def read(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line.startswith('{')]
events=read(base/'meter.jsonl')
assert not any(e['event']=='measurement_error' for e in events)
start,= (e for e in events if e['event']=='start')
drain,= (e for e in events if e['event']=='drain')
begin=start['score_start']; cutoff=start['score_end']; end=drain['t']; elapsed=end-begin
assert 1800<=elapsed<=1960
def classify_time(t):
    return 'warmup' if t<begin else 'scored' if t<cutoff else 'drain'
rs=[e for e in events if e['event']=='receipt']
scored=[e for e in rs if classify_time(e['start'])=='scored']
assert len(scored)>0 and all(e['t']<=end for e in scored)
searches=[e for e in events if e['event']=='search_end' and begin<=e['start']<cutoff]
launch_seconds=sum(e['t']-e['start'] for e in searches)
native_seconds=sum(e['data']['search_seconds'] for e in scored)
tickets=set(); counts=collections.Counter()
candidate={}
share_bits=set();net_bits=set();jobs=set()
for e in rs:
    d=e['data']
    if e['counts'].get('winner'):
        assert d['plain_proof_sha256'] not in candidate
        candidate[d['plain_proof_sha256']]=e
    attempted=0
    for batch in d['batches']:
        for off in range(1,batch['attempts']+1):
            key=d['incomplete_header_sha256'],batch['seed'],off
            assert key not in tickets
            tickets.add(key); attempted+=1
    assert sum(e['counts'].values())==d['official_verifier_calls']==d['attempts_checked']==attempted
    assert d['verified_target_proofs']==e['counts'].get('winner',0)
    if classify_time(e['start'])=='scored':
        counts.update(e['counts']);share_bits.add(d['share_bits']);net_bits.add(d['network_bits']);jobs.add(d['job_id'])
eligible=counts['winner']+counts['eligible_miss']; work=eligible*16*16*1024
miner=read(base/'miner.log')
before,old=ledger(base/'before.sqlite3');after,new=ledger(base/'after.sqlite3')
assert all(after.get(k)==v for k,v in before.items())
added = {key: after[key] for key in after.keys() - before.keys()}
# Only this exact earlier capture predates sender instrumentation.
legacy_bits = None
if hashlib.sha256((base/'miner.log').read_bytes()).hexdigest() == 'f18857bab083636d2313b783e8a1d8b70a9e556b10e693fcf20d8eaf2e5bbed2':
    observed = {int(e['share_bits'], 16) for e in miner if e['event'] == 'job'}
    changes = {int(e['compact'], 16) for e in miner if e['event'] == 'difficulty'}
    assert changes == observed == {0x1e0fffff}
    legacy_bits, = observed
acks, accepted_work, full_ack, scoped_ack, unknown, unattributed = reconcile(
    miner, candidate, added, classify_time, certificate, work_credit, legacy_bits=legacy_bits)
matched = {a['wire'] for a in acks}
assert new.get('accepted',0)-old.get('accepted',0)==len(acks)+len(unattributed)
proof_ms = [a['proof_ms'] for a in acks if a['cohort']=='scored']
delays = [a['submit_ms'] for a in acks if a['cohort']=='scored']
(root/'unresolved.json').write_text(json.dumps(dict(run_unknown=unknown,uncredited_receipts=unattributed),indent=2)+'\n')
tele=read(base/'telemetry.jsonl')
def interp_mean(rows,field,left,right):
    samples=[(e['monotonic'],field(e)) for e in rows]
    energy=cov=0; gaps=[]
    for (a,v),(b,w) in zip(samples,samples[1:]):
        lo=max(left,a);hi=min(right,b)
        if hi<=lo:continue
        assert b>a and v is not None and w is not None
        vlo=v+(w-v)*(lo-a)/(b-a);vhi=v+(w-v)*(hi-a)/(b-a)
        energy+=(vlo+vhi)/2*(hi-lo);cov+=hi-lo;gaps.append(b-a)
    assert cov>0 and cov>=right-left-2
    return dict(coverage_s=cov,board_energy_j=energy,board_mean_w=energy/cov,max_gap_s=max(gaps))
power=interp_mean(tele,lambda e:e['dev']['board_w'],begin,end)
in_window=[e for e in tele if begin<=e['monotonic']<=end]
def cpu(e):
    return dict((k,int(v)) for k,v in (l.split() for l in e['c']['cpu.stat'].splitlines()))
a,b=map(cpu,(in_window[0],in_window[-1]))
all_stats=json.loads((base/'statistics.json').read_text())
final_counter=all_stats['counters']
assert sum(e['data']['attempts_checked'] for e in rs)==final_counter['attempts']
assert (base/'miner.exit').read_text().strip()=='0'
assert read(base/'terminal.jsonl')[-1]['owners']==[]
anchor=start['utc']-start['t']
wall=lambda dt:datetime.datetime.fromtimestamp(dt+anchor,datetime.timezone.utc).isoformat()
log_times=lambda e:datetime.datetime.fromisoformat(e['timestamp']).timestamp()-anchor
window_logs=[e for e in miner if 'timestamp' in e and begin<=log_times(e)<=end]
def range_summary(x):
    return dict(min=min(x),median=statistics.median(x),max=max(x)) if x else None
record=dict(schema='sidecar-fp8-eligible-tickets-v1',network='private Testnet2 / V4 B200',backend='native packed-warp, 8-attempt audited worker batches, singleton stock prover, 4 threads',warmup_s=300,score_utc=wall(begin),admission_end_utc=wall(cutoff),drained_utc=wall(end),admission_window_s=cutoff-begin,wall_including_drain_s=elapsed,drain_s=end-cutoff,scored_completed_attempts=sum(counts.values()),cohort_counts=counts,scored_eligible_tickets=eligible,ticket_work=262144,scored_work=work,full_wall_effective_hps=work/elapsed,search_launch_seconds=launch_seconds,active_search_hps=work/launch_seconds,successful_native_engine_s=native_seconds,scored_jobs_with_completed_work=len(jobs),share_bits=sorted(map(hex,share_bits)),network_bits=sorted(map(hex,net_bits)),scored_acknowledgments=scoped_ack,scored_accepted_work=float(accepted_work),private_pool_accepted_expected_work_per_s=float(accepted_work)/elapsed,scored_stale_proof_events_by_time=sum(e['event']=='stale' for e in window_logs),scored_proof_ms_for_accepted=range_summary(proof_ms),scored_submit_ms_for_accepted=range_summary(delays),run_counters=final_counter,run_server_counter_deltas={k:v-old.get(k,0) for k,v in new.items()},scored_peak_gpu_c=max(e['dev']['temperature_c'] for e in in_window),scored_peak_cpu_c=max(e['h']['cpu_package_temp_c'] for e in in_window),scored_max_rss_cgroup_bytes=max(int(e['c']['memory.current']) for e in in_window),scored_cpu_seconds=(b['usage_usec']-a['usage_usec'])/1e6,scored_throttled_s=(b['throttled_usec']-a['throttled_usec'])/1e6,scored_pressure_stalls=None,**power)
scored_jobs = [dict(time=e['timestamp'],generation=e['generation'],block_bits=e['block_bits'],share_bits=e['share_bits'])
               for e in window_logs if e['event']=='job']
record['reported_job_transitions_in_window']=len(scored_jobs)
record['difficulty_pairs_by_observed_job']=dict(collections.Counter(e['block_bits']+'/'+e['share_bits'] for e in scored_jobs))
record['scored_search_calls_all']=len(searches)
record['scored_search_calls_completed']=len(scored)
record['scored_uncredited_search_calls']=len(searches)-len(scored)
record['scored_reject_ack_count']=scoped_ack['share_rejected']
record['scored_unknown_ack_count']=scoped_ack['share_unknown']
record['scored_stale_ack_count']=scoped_ack['share_stale']
record['scored_stale_proof_reasons']=dict(collections.Counter(e['reason'] for e in window_logs if e['event']=='stale'))
record['time_boundary_method']='search dispatch time assigns warmup/scored cohort; post-cutoff submission and receipt join follows its originating search; all throttle/proof/transport waits through drain in denominator'
record['system_watts']=None
record['pending_submissions_at_close']=len(unknown) if all_stats['status']['state']=='stopped' else None
(root/'observed-job-transitions.json').write_text(json.dumps(scored_jobs,indent=2)+'\n')
record['accepted_within_fixed_window_by_ack_time']=sum(begin <= log_times(e) < cutoff for e in miner if e['event']=='share_accepted')
record['scored_cohort_accepts_after_cutoff']=sum(log_times({'timestamp':a['utc']})>=cutoff and a['cohort']=='scored' for a in acks)
record['warmup_cohort_accepts_at_or_after_score_start']=sum(log_times({'timestamp':a['utc']})>=begin and a['cohort']=='warmup' for a in acks)
record['fixed_window_completed_work_units']=sum(e['counts'].get('winner',0)+e['counts'].get('eligible_miss',0) for e in scored if e['t']<=cutoff)*262144
record['scored_reject_ack_reasons']=dict(collections.Counter(str(e.get('reason')) for e in miner if e['event']=='share_rejected' and classify_time(candidate[e['plain_proof_sha256']]['start'])=='scored'))
record['full_run_vs_scored_verified_accept_count']=[len(matched),scoped_ack['share_accepted']]
(root/'accepted-joins.json').write_text(json.dumps(acks,indent=2)+'\n')
(root/'LIVE_SCORE.json').write_text(json.dumps(record,indent=2)+'\n')
