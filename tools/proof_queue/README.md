# Bounded proof queue prototype

This Linux prototype schedules one-shot proof stages. The fixture exercises queue behavior with deterministic bytes. The dense FP8 adapter runs an operator-supplied stock Pearl prover and an independent stock verifier in separate child processes. The caller owns admission, current job state and pool submission.

Use Python 3.12 on Linux to run the tests.

```sh
cd tools/proof_queue
python3 -B -m unittest -v test_proof_queue test_parent_exit
```

The queue allows one task per worker, with up to two workers. By default it holds at most four outstanding entries and 256 KiB of queued and active witnesses. Each task binds the current job, generation, session, target, header and witness. A separate verifier process checks proof bytes before the queue issues a one-use receipt. Changing the job, target or session invalidates previous work. Timeouts and cancellation reap the direct child before a slot can be reused. A failed reap closes the queue to new work.

The fixture verifier checks deterministic digests. Passing this suite establishes process and receipt behavior for the fixture. The artifact identity echoed by a fixture does not identify the proof library a native child loaded. Before integrating the native prover, bind the actual loaded library to its source and runtime receipt, and verify supervisor-loss containment and descendant cleanup within the intended service cgroup. Independent stock proof verification and authenticated peer operation also require separate qualification. Configure only trusted, pinned child programs that run inline and do not launch descendants. Apply CPU, memory, swap, task and device limits externally. The active client must retain ownership of the final freshness check and submission.

## Gate for comparing two workers

A separate matched stock 1×2 run measured 90.08 s cold and 74.48 s resident, versus 47.82 s and 39.15 s for the retained 1×4 run. Both used the same stock module, witness and verifier. The new certificates passed independent share-target verification. The 1×2 cgroup peaked at 7.95 GiB. Two observed producer process peaks sum to 15.87 GiB before service overhead, so the existing 14 GiB envelope remains single-prover. The sum is a sizing estimate from individual observations. [Measured proof architecture](../../docs/milestones/2026-12-06-fp8-architecture.md)

A simultaneous 2×2 comparison requires a second independent host or demonstrated lower prover memory and a fresh admission that covers both producers, verification and reserve. Compare against 1×4 with matched inputs and retirement policy. Count independently verified results over the full wall time including drain. The 2×2 configuration has not been run.


## Native dense FP8 stages

Configure the producer and verifier as separate `Stage` commands pointing to the pinned
`native_worker.py` script. The producer arguments are `produce ABS_PEARL_EXTENSION SHA256 --threads N`.
The verifier uses `verify ABS_PEARL_EXTENSION SHA256 --threads N --blake3 ABS_BLAKE3_EXTENSION --blake3-sha256 SHA256`.
Use locally trusted absolute paths and the digests of the provisioned binaries. Both commands check the open file and its executable mapping in their own process.

Each stage verifies the exact header, share target, ancestor chain and plaintext witness. The verifier reconstructs the dense public statement through the tile bases and checks the stock certificate at the submitted difficulty. The stock verifier binds the remaining jackpot digest. The queue accepts a receipt only while the original generation is current. A Linux parent-death signal terminates the stage if the supervisor dies. The stage command runs native work within that process and the outer service supplies resource bounds and group cleanup. This adapter creates a new prover for each request, so its timings include setup. The existing resident miner is a separate comparison.

In one four-thread offline run, the queue generated a fresh stock certificate in 48.80 s and completed a separate stock verification in 9.49 s. The verifier refused a corrupted proof and a valid proof paired with a different witness from the same job. A retired result could not be consumed. The 13 focused tests included loss of the supervisor during an inert child request. The service exited successfully and its cgroup was removed. These results cover a single local worker. Authenticated miner submission, real-time retirement and multiple resident workers need separate qualification.
