import asyncio
from copy import copy
import unittest
from types import SimpleNamespace as Obj
from unittest.mock import AsyncMock, Mock
from pipeline import MAX_BATCHES_PER_LOOKAHEAD, Lookahead, MAX_WITNESS_BYTES, pipelined_miner, same_assignment


def job():
    return Obj(session_id='A',generation=1,template=object(),invalidated=asyncio.Event(),
               retired=asyncio.Event(),mining=Obj(share_bits=7,incomplete_header_bytes=b'h'))


class PipelineTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.current=job()
        self.emit=Mock()
        self.backend=Obj(search=AsyncMock(return_value=Obj(proof=b'opening',sha256='one')))
        self.p=Lookahead(self.backend,lambda: self.current,self.emit)

    async def test_one_search_with_backpressure(self):
        for i in range(12):self.p.start(copy(self.current))
        await asyncio.sleep(0)
        self.assertEqual(self.backend.search.await_count,1)
        self.assertEqual((await self.p.search(copy(self.current))).proof,b'opening')
        self.assertIsNone(self.p.task)
        self.assertEqual(self.backend.search.await_count,1)

    async def test_obsolete_ready_witness_discarded(self):
        self.p.start(self.current)
        await asyncio.sleep(0)
        self.backend.search.return_value=Obj(proof=b'fresh',sha256='new')
        self.current=job()
        self.assertEqual((await self.p.search(self.current)).proof,b'fresh')
        self.assertEqual(self.backend.search.await_count,2)

    async def test_retired_during_search(self):
        async def retire(_):
            self.current.retired.set()
            return Obj(proof=b'old',sha256='old')
        self.backend.search.side_effect=retire
        self.p.start(self.current)
        self.assertIsNone(await self.p.search(copy(self.current)))

    async def test_assignment_includes_connection_generation_and_target(self):
        for field,v in [('session_id','B'),('generation',2),('template',object()),
                        ('invalidated',asyncio.Event()),('retired',asyncio.Event()),
                        ('mining',Obj(share_bits=6,incomplete_header_bytes=b'h')),
                        ('mining',Obj(share_bits=7,incomplete_header_bytes=b'other'))]:
            changed=copy(self.current);setattr(changed,field,v)
            self.assertFalse(same_assignment(self.current,changed),field)

    async def test_session_exit_joins_search(self):
        ended=asyncio.Event()
        async def search(_):
            try: await asyncio.Event().wait()
            finally: ended.set()
        self.backend.search.side_effect=search
        self.p.start(self.current);await asyncio.sleep(0)
        await self.p.close()
        self.assertTrue(ended.is_set())
        self.assertIsNone(self.p.task)

    async def test_oversize_and_search_failure(self):
        self.backend.search.return_value=Obj(proof=b'x'*(MAX_WITNESS_BYTES+1))
        self.p.start(self.current)
        with self.assertRaisesRegex(RuntimeError,'byte limit'):await self.p.search(self.current)
        self.backend.search.side_effect=OSError('failed search')
        self.p.start(self.current)
        with self.assertRaisesRegex(OSError,'failed search'):await self.p.search(self.current)

    async def test_actual_overlap_and_one_consumer(self):
        class Base:
            async def run_session(miner,session):
                await miner.process(session,self.current,Obj(proof=b'first',sha256='first'))
                self.assertEqual((await miner.searcher.search(self.current)).proof,b'opening')
            async def process(miner,session,job,candidate):
                self.assertEqual(candidate.sha256,'first')
                for _ in range(3):
                    await asyncio.sleep(0)
                self.assertEqual(self.backend.search.await_count,1)
                self.assertTrue(miner.searcher.task.done())
        obj=pipelined_miner(Base)()
        obj.searcher=self.backend; obj.proofs=set();obj.current=lambda s,j: True;obj.stats=Obj(log=self.emit)
        await obj.run_session(Obj(work_cache=Obj(work=lambda:copy(self.current))))
        self.assertIs(obj.searcher,self.backend)
        self.assertEqual(self.backend.search.await_count,1)

    async def test_misses_continue_until_first_witness(self):
        self.backend.search.side_effect=[None,None,Obj(proof=b'won',sha256='one')]
        self.p.start(self.current)
        self.assertEqual((await self.p.search(self.current)).proof,b'won')
        self.assertEqual(self.backend.search.await_count,3)

    async def test_misses_stop_at_batch_or_time_limit(self):
        self.backend.search.return_value=None
        self.p.start(self.current)
        self.assertIsNone(await self.p.search(self.current))
        self.assertEqual(self.backend.search.await_count,MAX_BATCHES_PER_LOOKAHEAD)
        self.p.may_start=lambda:False
        self.p.start(self.current)
        self.assertIsNone(await self.p.search(self.current))
        self.assertEqual(self.backend.search.await_count,MAX_BATCHES_PER_LOOKAHEAD)

    async def test_existing_duplicate_does_not_prefetch(self):
        class Base:
            async def process(miner,s,j,c):self.assertIn(c.sha256,miner.proofs)
        obj=pipelined_miner(Base)()
        obj.searcher=self.p;obj.proofs={'one'};obj.current=lambda s,j: True
        await obj.process(None,self.current,Obj(sha256='one'))
        self.assertIsNone(self.p.task)


if __name__=='__main__':unittest.main()
