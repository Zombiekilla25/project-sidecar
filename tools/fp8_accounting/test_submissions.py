import unittest
from fractions import Fraction
from hashlib import sha256

from submissions import reconcile


class ReconciliationTests(unittest.TestCase):
    def setUp(self):
        self.wire = b'fixture serialized certificate'
        self.key = sha256(self.wire).hexdigest()
        self.header = b'fixture header'
        self.header_hash = sha256(self.header).hexdigest()
        self.origin = dict(job_id='J', share_bits=4, candidate_id='C', pool_generation='first',
                           session_id='session', incomplete_header_sha256=self.header_hash, network_bits=1)
        self.candidates = {'W': dict(data=self.origin, start=300)}
        self.send = dict(event='submission_binding', plain_proof_sha256='W', wire_sha256=self.key,
                         job_id='J', session_id='session', incomplete_header_sha256=self.header_hash,
                         launch_generation='first', launch_bits=4, submit_generation='second',
                         share_bits=8, difficulty_rechecked=True)
        self.ack = dict(event='share_accepted', plain_proof_sha256='W', wire_sha256=self.key,
                        timestamp='after-cutoff', prove_ms=10, submit_ms=1)
        self.row = ['J', 77, 8, self.header, self.wire]
        self.jackpot = 7

    def score(self, events, rows=True):
        return reconcile(events, self.candidates, {self.key: self.row} if rows else {},
                         lambda t: 'scored' if 300 <= t < 2100 else 'warmup',
                         lambda h, w: (16, 16, 1024, 1, self.jackpot),
                         lambda target, h, w, k: (target, Fraction(32, target)))

    def test_refresh_uses_new_bound_and_weight_keeps_launch_cohort(self):
        joins, credit, *_ = self.score([self.send, self.ack])
        self.assertEqual((joins[0]['bits'], joins[0]['cohort'], credit), ('0x8', 'scored', 4))
        self.assertEqual(self.origin['share_bits'], 4)
        self.candidates['W']['start'] = 299
        joins, credit, *_ = self.score([self.send, self.ack])
        self.assertEqual((joins[0]['cohort'], credit), ('warmup', 0))

    def test_refresh_requires_stock_recheck(self):
        with self.assertRaisesRegex(ValueError, 'refresh'):
            self.score([dict(self.send, difficulty_rechecked=False), self.ack])

    def test_receipt_job_header_wire_and_target(self):
        for i, replacement in [(0, 'foreign job'), (2, 4), (3, b'foreign header'), (4, b'other wire')]:
            with self.subTest(i=i):
                old = self.row[i]
                self.row[i] = replacement
                with self.assertRaises(ValueError):
                    self.score([self.send, self.ack])
                self.row[i] = old

    def test_search_lineage(self):
        for k in ('job_id', 'session_id', 'incomplete_header_sha256', 'launch_generation', 'launch_bits'):
            with self.subTest(k=k), self.assertRaises(ValueError):
                self.score([{**self.send, k: 'other'}, self.ack])

    def test_ack_replay_refused(self):
        with self.assertRaises(ValueError):
            self.score([self.send, self.ack, self.ack])

    def test_tightened_bound_still_checked(self):
        self.row[2] = 2
        with self.assertRaisesRegex(ValueError, 'certificate'):
            self.score([dict(self.send, share_bits=2), self.ack])

    def test_interrupted_anonymous_never_credited_even_with_durable_row(self):
        joins, credit, full, scored, unresolved, extra = self.score([dict(event='share_unknown')])
        self.assertEqual((joins, credit, full['share_unknown'], scored['share_unknown']), ([], 0, 1, 0))
        self.assertEqual(unresolved, [dict(wire=None, witness=None)])
        self.assertEqual(extra, [self.key])

    def test_anonymous_outcome_with_a_send_does_not_infer_cohort_from_order(self):
        joins, credit, _, scored, unresolved, _ = self.score([self.send, dict(event='share_unknown')])
        self.assertEqual((joins, credit, scored['share_unknown'], unresolved[0]['witness']), ([], 0, 0, None))

    def test_known_wire_binds_unknown_to_launch_only(self):
        joins, credit, _, scored, unresolved, extra = self.score([
            self.send, dict(event='share_unknown', wire_sha256=self.key)])
        self.assertEqual((joins, credit, scored['share_unknown'], unresolved[0]['witness'], extra),
                         ([], 0, 1, 'W', [self.key]))

    def test_other_accepted_wire_cannot_be_excused_by_known_unknown(self):
        with self.assertRaisesRegex(ValueError, 'unexplained'):
            self.score([dict(event='share_unknown', wire_sha256='other')])

    def test_anonymous_send_cannot_hide_contradictory_receipt(self):
        with self.assertRaisesRegex(ValueError, 'refused'):
            self.score([self.send, dict(self.ack, event='share_rejected'), dict(event='share_unknown')])

    def test_missing_sender_and_orphan_receipt_refused(self):
        with self.assertRaisesRegex(ValueError, 'missing submission target'):
            self.score([self.ack])
        with self.assertRaisesRegex(ValueError, 'unexplained'):
            self.score([])


if __name__ == '__main__':
    unittest.main()
