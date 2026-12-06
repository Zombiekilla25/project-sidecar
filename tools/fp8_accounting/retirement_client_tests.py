import asyncio
from types import SimpleNamespace
from unittest import IsolatedAsyncioTestCase
from unittest.mock import Mock

from sidecar_pool.runtime import Miner, RetiredProof


class LateRetirement(IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.started = asyncio.Event()
        self.finish = asyncio.Event()
        self.fail = False
        self.job = SimpleNamespace(generation='g1', retired=asyncio.Event(),
                                   mining=SimpleNamespace(incomplete_header_bytes=b'header'))
        async def work(*args):
            self.started.set()
            await self.finish.wait()
            if self.fail:
                raise RuntimeError('broken proof')
            return b'public', b'proof'
        self.miner = object.__new__(Miner)
        self.miner.prover = SimpleNamespace(prove=work)
        self.miner.stats = Mock()
        self.miner.settings = SimpleNamespace(proof_timeout=1)
        self.miner.retain_late_retirements = True
        self.miner.late_proof_seconds = 0
        self.miner.max_discard_wait = 0.04

    async def retire(self):
        task = asyncio.create_task(self.miner.prove_current(self.job, 'witness'))
        await self.started.wait()
        self.job.retired.set()
        return task

    async def verdict(self, task):
        with self.assertRaises(RetiredProof) as result:
            await task
        return result.exception.in_flight

    async def test_completed_late_result_discarded_and_worker_retained(self):
        task = await self.retire()
        asyncio.get_running_loop().call_later(0.01, self.finish.set)
        self.assertFalse(await self.verdict(task))
        self.assertTrue(self.miner.stats.log.call_args.kwargs['reused'])

    async def test_grace_expiry_restarts(self):
        self.assertTrue(await self.verdict(await self.retire()))
        self.assertFalse(self.miner.stats.log.call_args.kwargs['reused'])

    async def test_failed_worker_cannot_be_reused(self):
        self.fail = True
        task = await self.retire()
        asyncio.get_running_loop().call_later(0.01, self.finish.set)
        self.assertTrue(await self.verdict(task))

    async def test_early_retirement_immediate_restart(self):
        self.miner.late_proof_seconds = 33
        self.assertTrue(await self.verdict(await self.retire()))
        self.miner.stats.log.assert_not_called()

    async def test_hard_cancel_control(self):
        self.miner.retain_late_retirements = False
        self.assertTrue(await self.verdict(await self.retire()))
        self.miner.stats.log.assert_not_called()

    async def test_deadline_still_bounds_grace(self):
        self.miner.settings.proof_timeout = .015
        with self.assertRaises(TimeoutError):
            await (await self.retire())

    async def test_shutdown_during_grace_propagates(self):
        task = await self.retire()
        await asyncio.sleep(.005)
        task.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await task
