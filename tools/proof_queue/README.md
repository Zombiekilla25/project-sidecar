# Bounded proof queue prototype

This standalone Python prototype exercises proof-worker scheduling with detached CPU fixture children. It uses the standard library and deterministic synthetic bytes. It opens no network listener and has no production prover, pool transport, device integration, or hardware dependencies.

Use Python 3.12 on Linux to run the tests.

```sh
cd tools/proof_queue
python3 -B -m unittest -v test_proof_queue
```

The queue allows one task per worker, with up to two workers. By default it holds at most four outstanding entries and 256 KiB of queued and active witnesses. Each task binds the current job, generation, session, target, header and witness. A separate verifier process checks proof bytes before the queue issues a one-use receipt. Changing the job, target or session invalidates previous work. Timeouts and cancellation reap the direct child before a slot can be reused. A failed reap closes the queue to new work.

The fixture verifier checks deterministic digests. Passing this suite establishes process and receipt behavior for the fixture. Native proving, process containment on supervisor loss, independent stock proof verification and authenticated peer operation require separate qualification. Configure only trusted, pinned child programs that run inline and do not launch descendants. Apply CPU, memory, swap, task and device limits externally. The active client must retain ownership of the final freshness check and submission.

## Gate for comparing two workers

The [published one-worker, four-thread run](../../docs/run-logs/2026-12-06-native-resident-prover.md) measured an 8.02 GiB peak for the full cgroup under a 14 GiB cap. Doubling that observed peak is a conservative sizing estimate of 16.04 GiB. Actual peak overlap and the two-thread worker's memory are unmeasured here.

First measure one stock producer with two threads on matched inputs and an independent stock verifier. Use the measured cgroup peak, per-process memory and observed thermal margin to decide whether two such producers plus verifier and host reserve fit. Only admit a 2×2 arm after that gate passes. Compare it against 1×4 under the same total CPU budget, input and retirement trace. Count independently verified results over the full wall time including drain. A dual-worker performance claim requires that measured comparison.
