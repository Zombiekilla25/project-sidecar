"""One speculative GPU search while one stock proof is being processed."""
import asyncio
from time import monotonic

MAX_WITNESS_BYTES = 128 * 1024
MAX_BATCHES_PER_LOOKAHEAD = 64


def same_assignment(left, right):
    # The stock cache constructs a fresh Job object on every work() call.
    return (right is not None and left.session_id == right.session_id
            and left.generation == right.generation and left.template is right.template
            and left.invalidated is right.invalidated and left.retired is right.retired
            and left.mining.share_bits == right.mining.share_bits
            and left.mining.incomplete_header_bytes == right.mining.incomplete_header_bytes
            and not left.invalidated.is_set() and not left.retired.is_set())


class Lookahead:
    def __init__(self, searcher, live_job, emit, may_start=lambda: True):
        self.searcher = searcher
        self.live_job = live_job
        self.emit = emit
        self.may_start = may_start
        self.ready_at = None
        self.task = None
        self.job = None

    def start(self, job):
        if self.task is not None or not same_assignment(job, self.live_job()):
            return
        self.job = job
        self.task = asyncio.create_task(self._search(job), name="sidecar-prefetch")

    async def _search(self, job):
        start = monotonic()
        self.emit('prefetch_start', generation=job.generation, start=start)
        try:
            batches = 0
            candidate = None
            while (batches < MAX_BATCHES_PER_LOOKAHEAD and self.may_start()
                   and same_assignment(job, self.live_job())):
                candidate = await self.searcher.search(job)
                batches += 1
                if candidate is not None:
                    break
                await asyncio.sleep(0)
            size = 0 if candidate is None else len(candidate.proof)
            if size > MAX_WITNESS_BYTES:
                raise RuntimeError('Prefetched proof exceeds the witness byte limit')
            self.ready_at = monotonic()
            self.emit('prefetch_ready', generation=job.generation, start=start,
                      end=self.ready_at, witness_bytes=size, batches=batches)
            return candidate
        except asyncio.CancelledError:
            self.emit('prefetch_cancel', generation=job.generation, start=start, end=monotonic())
            raise

    async def close(self):
        if self.task is None:
            return
        task, job = self.task, self.job
        self.task = self.job = None
        task.cancel()
        try:
            await task
        except asyncio.CancelledError:
            pass
        finally:
            self.emit('prefetch_discard', generation=job.generation, end=monotonic())

    async def search(self, job):
        if self.task is None:
            return await self.searcher.search(job)
        if not same_assignment(self.job, job):
            await self.close()
            return await self.searcher.search(job)
        task = self.task
        try:
            candidate = await task
            if not same_assignment(job, self.live_job()):
                self.emit('prefetch_discard', generation=job.generation, end=monotonic())
                return None
            now = monotonic()
            self.emit('prefetch_take', generation=job.generation, end=now, held_s=now-self.ready_at)
            return candidate
        finally:
            self.task = self.job = None


def pipelined_miner(base, may_start=lambda: True):
    """Preserve the stock verifier, proof worker, generation ledger and sole sender."""
    class PipelinedMiner(base):
        async def run_session(self, session):
            plain = self.searcher
            pending = Lookahead(plain, session.work_cache.work, self.stats.log, may_start)
            self.searcher = pending
            try:
                return await super().run_session(session)
            finally:
                try:
                    await pending.close()
                finally:
                    self.searcher = plain

        async def process(self, session, job, candidate):
            if (isinstance(self.searcher, Lookahead) and may_start() and candidate.sha256 not in self.proofs
                    and self.current(session, job)):
                self.searcher.start(job)
            return await super().process(session, job, candidate)
    return PipelinedMiner
