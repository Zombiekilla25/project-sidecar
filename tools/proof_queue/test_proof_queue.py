import asyncio
from contextlib import suppress
from dataclasses import replace
import os
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace as Obj
import unittest

from proof_queue import ProofQueue, Scope, Stage, Worker, call_stage, digest

SCRIPT = Path(__file__).with_name('fixture_worker.py').resolve()
HEADER = bytes(range(76))
SCOPE = Scope('session-a', '01', 'job-1', digest(HEADER), digest(b'[]'), 0x207fffff, 0x1d00ffff)


class PipeWakeupLoop(asyncio.SelectorEventLoop):
    """Exercise the same queue under the RGB class' socketpair denial."""

    def _make_self_pipe(self):
        self.read_fd, self.write_fd = os.pipe2(os.O_NONBLOCK | os.O_CLOEXEC)
        self._add_reader(self.read_fd, self._read_from_self)

    def _close_self_pipe(self):
        self._remove_reader(self.read_fd)
        os.close(self.read_fd)
        os.close(self.write_fd)
        self.write_fd = -1

    def _read_from_self(self):
        with suppress(BlockingIOError):
            while os.read(self.read_fd, 4096):
                pass

    def _write_to_self(self):
        with suppress(OSError):
            os.write(self.write_fd, b'\0')


class QueueTests(unittest.IsolatedAsyncioTestCase):
    def _setupAsyncioRunner(self):
        self._asyncioRunner = asyncio.Runner(debug=True, loop_factory=PipeWakeupLoop)

    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory()))

    def make(self, producer='ok', verifier='ok', **limits):
        def stage(name, role, mode):
            artifact = digest(name.encode())
            return Stage(sys.executable, str(SCRIPT), digest(SCRIPT.read_bytes()), artifact,
                         (role, artifact, mode, str(self.root / name)))
        self.queue = ProofQueue([Worker('a', stage('a', 'produce', producer)), Worker('b', stage('b', 'produce', 'ok'))],
                                stage('verify', 'verify', verifier), **limits)
        self.queue.set_scope(SCOPE)
        return self.queue

    def offer(self, content=b'witness', ttl=3):
        q = self.queue
        return q.offer(q.scope, HEADER, content, q.now()+ttl)

    async def pid(self, name):
        file = self.root/name
        async with asyncio.timeout(2):
            while not file.exists() or not file.stat().st_size:
                await asyncio.sleep(.005)
        return int(file.read_text())

    def reaped(self, pid):
        with self.assertRaises(ProcessLookupError):
            os.kill(pid, 0)

    async def test_a_fixture_spawn_and_protocol(self):
        q = self.make()
        ident = self.offer()
        result = await call_stage(q.workers['a'].producer, q.waiting[0].request(), 2)
        self.assertEqual(result['task'], ident)

    async def test_two_workers_exact_receipts_and_one_use(self):
        q = self.make()
        a, b = self.offer(b'first'), self.offer(b'second')
        x, y = await asyncio.gather(q.run_one('a'), q.run_one('b'))
        self.assertEqual([(x.task, x.state), (y.task, y.state)], [(a, 'VERIFIED'), (b, 'VERIFIED')])
        for ident, content, worker in ((a,b'first','a'),(b,b'second','b')):
            receipt = q.consume(ident, SCOPE)
            self.assertEqual((receipt.task, receipt.witness_sha256, receipt.worker), (ident, digest(content), worker))
            self.assertEqual((receipt.producer_sha256, receipt.verifier_sha256), (digest(worker.encode()), digest(b'verify')))
            self.assertEqual((receipt.public_data_sha256,receipt.proof_data_sha256),
                             (digest(receipt.public_data), digest(receipt.proof_data)))
            with self.assertRaises(ValueError):
                q.consume(ident, SCOPE)
            with self.assertRaisesRegex(ValueError, 'duplicate'):
                self.offer(content)
        for name in ('a', 'b', 'verify'):
            self.reaped(await self.pid(name))

    async def test_bounds_include_active_witness_and_unconsumed_results(self):
        q = self.make('slow', max_tasks=2, witness_budget=10)
        self.offer(b'12345678')
        running = asyncio.create_task(q.run_one('a'))
        pid = await self.pid('a')
        with self.assertRaises(BufferError):
            self.offer(b'234')
        with self.assertRaisesRegex(ValueError, 'unavailable'):
            await q.run_one('a')
        ident = self.offer(b'12')
        self.assertEqual((await q.run_one('b')).state, 'VERIFIED')
        with self.assertRaises(BufferError):
            self.offer(b'1')
        q.consume(ident, SCOPE)
        self.offer(b'1')
        q.set_scope(None)
        self.assertEqual((await running).state, 'STALE')
        self.reaped(pid)
        self.assertFalse(q.waiting)

    async def test_target_rollover_during_verification_reaps_and_discards(self):
        q = self.make(verifier='slow')
        old_id = self.offer()
        running = asyncio.create_task(q.run_one('a'))
        verifier_pid = await self.pid('verify')
        new_scope = replace(SCOPE, share_bits=SCOPE.share_bits-1)
        q.set_scope(new_scope)
        self.assertEqual((await running).state, 'STALE')
        self.reaped(verifier_pid)
        with self.assertRaises(ValueError):
            q.consume(old_id, new_scope)
        self.assertNotEqual(self.offer(), old_id)

    async def test_generation_and_session_rollover_flush_verified_receipt(self):
        for fresh in (replace(SCOPE, generation='02'), replace(SCOPE, session='session-b')):
            with self.subTest(fresh=fresh):
                q = self.make()
                ident = self.offer()
                self.assertEqual((await q.run_one('a')).state, 'VERIFIED')
                with self.assertRaises(ValueError):
                    q.consume(ident, fresh)
                q.set_scope(fresh)
                with self.assertRaises(ValueError):
                    q.consume(ident, fresh)
                self.assertNotEqual(self.offer(), ident)

    async def test_timeout_reaps_before_releasing_slot(self):
        for phase in ('producer','verifier'):
            with self.subTest(phase=phase):
                q = (self.make('slow', prove_timeout=.35) if phase == 'producer'
                     else self.make(verifier='slow', verify_timeout=.35))
                self.offer()
                outcome = await q.run_one('a')
                self.assertEqual(outcome.state, 'TIMEOUT')
                self.reaped(await self.pid('a' if phase == 'producer' else 'verify'))
                self.assertFalse(q.active)
                self.assertFalse(q.ready)

    async def test_external_cancel_reaps_before_releasing_slot(self):
        q = self.make('slow')
        self.offer()
        running = asyncio.create_task(q.run_one('a'))
        pid = await self.pid('a')
        running.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await running
        self.reaped(pid)
        self.assertFalse(q.active)

    async def test_wrong_identity_corrupt_nonzero_and_oversize_refused(self):
        for producer, verifier in (('wrong-task','ok'), ('corrupt','ok'), ('die','ok'),
                                   ('oversize','ok'), ('ok','wrong-task'), ('ok','wrong-digest')):
            with self.subTest(producer=producer, verifier=verifier):
                q = self.make(producer, verifier)
                ident = self.offer()
                self.assertEqual((await q.run_one('a')).state, 'REFUSED')
                with self.assertRaises(ValueError):
                    q.consume(ident, SCOPE)
                self.reaped(await self.pid('a'))

    async def test_deadline_dedup_cap_and_input_identity(self):
        q = self.make(max_seen=1)
        ident = self.offer(ttl=.015)
        await asyncio.sleep(.04)
        self.assertIsNone(await q.run_one('b'))
        with self.assertRaises(ValueError):
            q.consume(ident, SCOPE)
        with self.assertRaises(BufferError):
            self.offer(b'other')
        q.set_scope(replace(SCOPE, generation='02'))
        with self.assertRaises(ValueError):
            q.offer(q.scope, b'x'*76, b'other', q.now()+1)
        with self.assertRaises(ValueError):
            q.offer(q.scope, HEADER, b'', q.now()+1)
        self.offer(b'other')

    async def test_client_seam_checks_plain_witness_and_live_scope(self):
        q = self.make()
        event = asyncio.Event()
        job = Obj(session_id=SCOPE.session, generation=SCOPE.generation, invalidated=event,
                  template=Obj(required_cert_version=4, job_id=SCOPE.job, header=Obj(target_bits=SCOPE.block_bits)),
                  mining=Obj(incomplete_header_bytes=HEADER, ancestor_headers=[], share_bits=SCOPE.share_bits))
        self.assertEqual(Scope.from_client_job(job), SCOPE)
        candidate = Obj(proof=b'witness')
        def refuse(*args):
            raise ValueError('unchanged verifier refused the witness')
        with self.assertRaisesRegex(ValueError, 'unchanged verifier'):
            q.offer_client(job, candidate, refuse, q.now()+2)
        event.set()
        with self.assertRaisesRegex(ValueError, 'stale'):
            q.offer_client(job, candidate, refuse, q.now()+2)
        self.assertFalse(q.waiting)
        event.clear()
        ident = q.offer_client(job, candidate, lambda j,c: self.assertEqual((j,c),(job,candidate)), q.now()+2)
        self.assertEqual((await q.run_one('a')).task, ident)


if __name__ == '__main__':
    unittest.main()
