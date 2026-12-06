"""Reconcile V4 miner events with search-launch receipts and durable peer receipts."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256


def require(condition, message):
    if not condition:
        raise ValueError(message)


def reconcile(events, candidates, receipts, cohort, certificate, work_credit, *, legacy_bits=None):
    """legacy_bits is ONLY for a verified fixed-target capture predating submit records."""
    sends = {}
    outcomes = []
    matched = set()
    unresolved = []
    accounted_sends = set()
    refused_wires = set()
    counts = Counter()
    scored = Counter()
    credit = Fraction()
    for event in events:
        kind = event['event']
        if kind == 'submission_binding':
            key = event['wire_sha256']
            require(key not in sends, 'duplicate submit binding')
            sends[key] = event
            continue
        if kind not in {'share_unknown', 'share_accepted', 'share_stale', 'share_rejected'}:
            continue
        counts[kind] += 1
        key = event.get('wire_sha256')
        send = sends.get(key)
        witness = event.get('plain_proof_sha256')
        if send is not None:
            require(key not in accounted_sends, 'duplicate submission outcome')
            accounted_sends.add(key)
            require(witness in (None, send['plain_proof_sha256']), 'outcome witness mismatch')
            witness = send['plain_proof_sha256']
        if kind == 'share_unknown':
            unresolved.append(dict(wire=key, witness=witness))
            if witness is None:
                continue
        require(witness in candidates, 'outcome has no matching search')
        launch = candidates[witness]
        origin = launch['data']
        group = cohort(launch['start'])
        if send is not None:
            for field in ('job_id', 'incomplete_header_sha256', 'session_id'):
                require(send[field] == origin[field], f'submitted {field} differs from search')
            require(send['launch_generation'] == origin['pool_generation'], 'wrong search generation')
            require(send['launch_bits'] == origin['share_bits'], 'wrong launch target')
            require(bool(send['submit_generation']), 'missing submission generation')
            if send['share_bits'] != origin['share_bits']:
                require(send['difficulty_rechecked'] is True, 'missing verified target refresh')
            else:
                require(send['submit_generation'] == origin['pool_generation'], 'unverified generation change')
        if kind != 'share_unknown':
            require(event.get('plain_proof_sha256') == witness, 'missing outcome witness')
        if group == 'scored':
            scored[kind] += 1
        if kind in ('share_rejected', 'share_stale'):
            refused_wires.add(key)
        if kind != 'share_accepted':
            continue
        require(key in receipts and key not in matched, 'missing or repeated durable acceptance')
        job, height, bits, header, wire = receipts[key]
        require(key == sha256(wire).hexdigest(), 'durable payload digest mismatch')
        require(job == origin['job_id'] and height > 0, 'durable job mismatch')
        require(sha256(header).hexdigest() == origin['incomplete_header_sha256'], 'durable header mismatch')
        if send is None:
            require(legacy_bits is not None and legacy_bits == origin['share_bits'] == bits,
                    'missing submission target binding')
        else:
            require(bits == send['share_bits'], 'durable and submitted target differ')
        h, w, k, network_bits, jackpot = certificate(header, wire)
        bound, weighted = work_credit(bits, h, w, k)
        require((h, w, k) == (16, 16, 1024) and network_bits == origin['network_bits']
                and jackpot <= bound, 'certificate outside profile or submission target')
        matched.add(key)
        outcomes.append(dict(wire=key, candidate=origin['candidate_id'], witness=witness,
                             job=job, height=height, cohort=group, bits=hex(bits),
                             utc=event['timestamp'], proof_ms=event['prove_ms'], submit_ms=event['submit_ms']))
        if group == 'scored':
            credit += weighted

    extra = set(receipts) - matched
    # A response may have been lost after a successful send. Never credit those rows.
    require(not (extra & refused_wires), 'durable receipt for a refused submission')
    known_unknown = {entry['wire'] for entry in unresolved if entry['wire'] is not None}
    anonymous = sum(entry['wire'] is None for entry in unresolved)
    require(len(set(sends) - accounted_sends) <= anonymous, 'submit binding without terminal outcome')
    require(len(extra - known_unknown) <= anonymous, 'unexplained durable acceptances')
    return outcomes, credit, counts, scored, unresolved, sorted(extra)
