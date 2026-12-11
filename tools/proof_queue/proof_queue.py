"""Offline single-event-loop queue for isolated, one-request proof subprocesses."""
import asyncio
import base64
from collections import deque
from dataclasses import asdict, dataclass
from hashlib import sha256
import json
import fcntl
from contextlib import contextmanager
import math
import os
import secrets
from pathlib import Path

HEADER_BYTES = 76
MAX_WITNESS = 256 * 1024
MAX_RESULT = 4 * 1024 * 1024
MAX_FRAME = 6 * 1024 * 1024


def digest(data):
    return sha256(data).hexdigest()


def encode(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


def b64(data):
    return base64.b64encode(data).decode('ascii')


def decode64(value, limit):
    if not isinstance(value, str) or len(value) > 4 * ((limit + 2) // 3):
        raise ValueError('oversize or malformed byte field')
    data = base64.b64decode(value, validate=True)
    if not data or len(data) > limit or b64(data) != value:
        raise ValueError('empty, oversize or noncanonical byte field')
    return data


@dataclass(frozen=True)
class Scope:
    session: str
    generation: str
    job: str
    header_sha256: str
    ancestors_sha256: str
    share_bits: int
    block_bits: int

    @classmethod
    def from_client_job(cls, job):
        """Use the active client's Job/MiningJob contract without importing it."""
        if job.template.required_cert_version != 4:
            raise ValueError('only FP8 certificate v4 is supported')
        return cls(job.session_id, job.generation, job.template.job_id,
                   digest(job.mining.incomplete_header_bytes),
                   digest(encode([b64(h) for h in job.mining.ancestor_headers])),
                   job.mining.share_bits, job.template.header.target_bits)


@dataclass(frozen=True)
class Task:
    id: str
    epoch: int
    deadline: float
    scope: Scope
    header: bytes
    witness: bytes

    def request(self):
        return {'task': self.id, 'scope': asdict(self.scope), 'cert_version': 4,
                'header': b64(self.header), 'witness': b64(self.witness),
                'witness_sha256': digest(self.witness)}


@dataclass(frozen=True)
class Stage:
    """Trusted local configuration. The seal pins the child script and artifact."""
    python: str
    script: str
    script_sha256: str
    artifact_sha256: str
    args: tuple[str, ...] = ()

    @contextmanager
    def command(self):
        if not Path(self.python).is_absolute() or not Path(self.script).is_absolute():
            raise ValueError('stage paths must be absolute')
        data = Path(self.script).read_bytes()
        if digest(data) != self.script_sha256:
            raise ValueError('child command differs from the local stage pin')
        fd = os.memfd_create('proof-stage', os.MFD_ALLOW_SEALING | os.MFD_CLOEXEC)
        with os.fdopen(fd, 'wb') as stage:
            stage.write(data)
            stage.flush()
            fcntl.fcntl(fd, fcntl.F_ADD_SEALS, fcntl.F_SEAL_WRITE | fcntl.F_SEAL_GROW |
                        fcntl.F_SEAL_SHRINK | fcntl.F_SEAL_SEAL)
            os.lseek(fd, 0, os.SEEK_SET)
            yield fd, (self.python, '-IBS', f'/proc/self/fd/{fd}', *self.args)


@dataclass(frozen=True)
class Worker:
    id: str
    producer: Stage


@dataclass(frozen=True)
class Receipt:
    task: str
    scope: Scope
    witness_sha256: str
    worker: str
    producer_script_sha256: str
    producer_sha256: str
    verifier_script_sha256: str
    verifier_sha256: str
    public_data_sha256: str
    proof_data_sha256: str
    prove_s: float
    verify_s: float
    public_data: bytes
    proof_data: bytes
    verifier_stage_args_sha256: str = ""


@dataclass(frozen=True)
class Outcome:
    task: str
    state: str


class Retired(Exception):
    pass


class Unreaped(RuntimeError):
    pass


# Linux prctl is installed in a fresh interpreter. Keep the parent check
# after prctl to close the fork-to-prctl race on unexpected supervisor exit.
_PARENT_FENCE = """
import ctypes, os, signal, sys
libc = ctypes.CDLL(None, use_errno=True)
if libc.prctl(1, signal.SIGKILL, 0, 0, 0) != 0:
    raise OSError(ctypes.get_errno(), 'PR_SET_PDEATHSIG')
if os.getppid() != int(sys.argv[1]):
    sys.exit(125)
os.execv(sys.argv[2], sys.argv[2:])
"""


async def call_stage(stage, request, reap_timeout):
    """One direct child per stage. Stage scripts must run native work in-process."""
    frame = encode(request)
    if len(frame) > MAX_FRAME:
        raise ValueError('oversize input frame')
    async def spawn():
        with stage.command() as (fd, argv):
            return await asyncio.create_subprocess_exec(
                stage.python, '-IBS', '-c', _PARENT_FENCE, str(os.getpid()), *argv,
                pass_fds=(fd,), stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.DEVNULL, start_new_session=True,
                env={'PATH': os.defpath, 'CUDA_VISIBLE_DEVICES': '-1', 'LC_ALL': 'C'})
    launch = asyncio.create_task(spawn())
    proc = None
    try:
        proc = await asyncio.shield(launch)
        proc.stdin.write(frame)
        await proc.stdin.drain()
        proc.stdin.close()
        try:
            await proc.stdout.readexactly(MAX_FRAME + 1)
        except asyncio.IncompleteReadError as error:
            raw = error.partial
        else:
            raise ValueError('oversize worker frame')
        status = await proc.wait()
        if status != 0:
            raise ValueError(f'child returned status {status}')
        return json.loads(raw)
    finally:
        if proc is None:
            # Resolve a cancellation racing spawn before returning the worker slot.
            proc = await launch
        if proc.returncode is None:
            try:
                proc.kill()
            except ProcessLookupError:
                pass
            # Drain the bounded transport concurrently with reaping. asyncio's
            # wait can depend on the paused pipe closing after a large reply.
            async def drain():
                while await proc.stdout.read(65536):
                    pass
            try:
                async with asyncio.timeout(reap_timeout):
                    await drain()
                    await proc.wait()
            except TimeoutError as error:
                raise Unreaped('could not reap isolated child within teardown budget') from error


async def stage_before_retirement(stage, request, retired, deadline, reap_timeout):
    if retired.is_set():
        raise Retired
    if asyncio.get_running_loop().time() >= deadline:
        raise TimeoutError
    child = asyncio.create_task(call_stage(stage, request, reap_timeout))
    stop = asyncio.create_task(retired.wait())
    try:
        done, _ = await asyncio.wait((child, stop), timeout=max(0, deadline - asyncio.get_running_loop().time()),
                                     return_when=asyncio.FIRST_COMPLETED)
        if retired.is_set():
            raise Retired
        if child not in done or asyncio.get_running_loop().time() >= deadline:
            raise TimeoutError
        return child.result()
    finally:
        for active in (child, stop):
            if not active.done():
                active.cancel()
        result, _ = await asyncio.gather(child, stop, return_exceptions=True)
        if isinstance(result, Unreaped):
            raise result


class ProofQueue:
    """Transitions, receipt consumption and current-job publication share one loop."""

    def __init__(self, workers, verifier, *, max_tasks=4, witness_budget=256 * 1024,
                 max_seen=4096, prove_timeout=90, verify_timeout=60, reap_timeout=2):
        workers = tuple(workers)
        self.workers = {w.id: w for w in workers}
        limits = (max_tasks, witness_budget, max_seen)
        if not (1 <= len(workers) == len(self.workers) <= 2 and len(workers) <= max_tasks
                and all(type(x) is int and x > 0 for x in limits)
                and all(math.isfinite(x) and x > 0 for x in (prove_timeout, verify_timeout, reap_timeout))):
            raise ValueError('invalid queue bounds or worker inventory')
        if any((w.producer.script_sha256, w.producer.args) == (verifier.script_sha256, verifier.args)
               for w in workers):
            raise ValueError('producer and independent verifier must use distinct stage commands')
        self.verifier = verifier
        self.max_tasks, self.witness_budget, self.max_seen = limits
        self.prove_timeout, self.verify_timeout, self.reap_timeout = prove_timeout, verify_timeout, reap_timeout
        self.scope = None
        self.run_id = secrets.token_hex(16)
        self.epoch = 0
        self.retired = asyncio.Event()
        self.waiting = deque()
        self.active = {}
        self.ready = {}
        self.seen = set()
        self.poisoned = False

    @staticmethod
    def now():
        return asyncio.get_running_loop().time()

    def set_scope(self, scope):
        """Call on authenticated job, target or session change, or with None on disconnect."""
        if scope != self.scope:
            self.retired.set()
            self.retired = asyncio.Event()
            self.scope = scope
            self.epoch += 1
            self.waiting.clear()
            self.ready.clear()
            self.seen.clear()

    def _prune(self, now):
        self.waiting = deque(task for task in self.waiting if now < task.deadline)
        self.ready = {key: item for key, item in self.ready.items() if now < item[0]}

    def offer(self, scope, header, witness, deadline):
        """Caller supplies a stock target-checked witness and local monotonic deadline."""
        now = self.now()
        self._prune(now)
        if self.poisoned or scope != self.scope or scope is None or not math.isfinite(deadline) or deadline <= now:
            raise ValueError('proof scope is unavailable or deadline expired')
        if (type(header) is not bytes or len(header) != HEADER_BYTES or digest(header) != scope.header_sha256
                or type(witness) is not bytes or not 0 < len(witness) <= MAX_WITNESS):
            raise ValueError('invalid proof input')
        task_id = digest(encode([self.run_id, self.epoch, asdict(scope), digest(witness)]))
        if task_id in self.seen:
            raise ValueError('duplicate task')
        tasks = (*self.waiting, *self.active.values())
        if (len(tasks) + len(self.ready) >= self.max_tasks or len(self.seen) >= self.max_seen
                or sum(len(t.witness) for t in tasks) + len(witness) > self.witness_budget):
            raise BufferError('proof queue full')
        self.seen.add(task_id)
        self.waiting.append(Task(task_id, self.epoch, deadline, scope, header, witness))
        return task_id

    def offer_client(self, job, candidate, check_candidate, deadline):
        """Bridge at the active client's unchanged plain-witness check."""
        scope = Scope.from_client_job(job)
        if job.invalidated.is_set() or scope != self.scope:
            raise ValueError('client job is stale')
        check_candidate(job, candidate)
        if job.invalidated.is_set():
            raise ValueError('client job retired during plain verification')
        return self.offer(scope, job.mining.incomplete_header_bytes, candidate.proof, deadline)

    async def run_one(self, worker_id):
        """Schedule at most one queued task into this worker and recheck at retirement."""
        if self.poisoned or worker_id in self.active:
            raise ValueError('proof worker unavailable')
        worker = self.workers[worker_id]
        self._prune(self.now())
        if not self.waiting:
            return None
        task = self.waiting.popleft()
        self.active[worker_id] = task
        event = self.retired
        request = task.request()
        begin = self.now()
        try:
            result = await stage_before_retirement(worker.producer, request, event,
                min(task.deadline, begin + self.prove_timeout), self.reap_timeout)
            proved = self.now()
            if (not isinstance(result, dict) or set(result) != {'task', 'artifact', 'public', 'proof'}
                    or result['task'] != task.id or result['artifact'] != worker.producer.artifact_sha256):
                raise ValueError('producer response identity differs')
            public = decode64(result['public'], MAX_RESULT)
            proof = decode64(result['proof'], MAX_RESULT)
            if len(public) + len(proof) > MAX_RESULT:
                raise ValueError('combined proof response too large')
            expected = {'task': task.id, 'artifact': self.verifier.artifact_sha256,
                        'witness_sha256': request['witness_sha256'], 'public_sha256': digest(public),
                        'proof_sha256': digest(proof)}
            verify_request = dict(request, public=result['public'], proof=result['proof'])
            verify_begin = self.now()
            verdict = await stage_before_retirement(self.verifier, verify_request, event,
                min(task.deadline, verify_begin + self.verify_timeout), self.reap_timeout)
            if (not isinstance(verdict, dict) or verdict.get('verified') is not True
                    or verdict != dict(expected, verified=True)):
                raise ValueError('independent verifier refused or returned different identity')
            end = self.now()
            if task.epoch != self.epoch or end >= task.deadline:
                raise Retired
            self.ready[task.id] = (task.deadline, Receipt(task.id, task.scope,
                request['witness_sha256'], worker.id, worker.producer.script_sha256,
                worker.producer.artifact_sha256, self.verifier.script_sha256, self.verifier.artifact_sha256,
                expected['public_sha256'], expected['proof_sha256'], proved-begin, end-verify_begin, public, proof,
                digest(encode(self.verifier.args))))
            return Outcome(task.id, 'VERIFIED')
        except Retired:
            return Outcome(task.id, 'STALE')
        except TimeoutError:
            return Outcome(task.id, 'TIMEOUT')
        except Unreaped:
            self.poisoned = True
            self.set_scope(None)
            return Outcome(task.id, 'CLEANUP_UNCONFIRMED')
        except (OSError, ValueError, RuntimeError):
            return Outcome(task.id, 'REFUSED')
        finally:
            self.active.pop(worker_id)

    def consume(self, task_id, current_scope):
        """Owner supplies live scope, without awaiting before its own final commit check."""
        self._prune(self.now())
        item = self.ready.get(task_id)
        if self.poisoned or item is None or current_scope != self.scope or item[1].scope != current_scope:
            raise ValueError('no verified result for this current scope')
        return self.ready.pop(task_id)[1]
