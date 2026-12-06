# Private Testnet2 accounting and proof timing, 6 December 2026

The RTX 3080 result in [PR #61](https://github.com/Zombiekilla25/project-sidecar/pull/61) stands. Replay reproduced the score, observed job transitions and all 43 durable acceptance joins byte for byte. Six accepts came from warmup and 37 from scored searches. The scored cohort also had two stale submission rejects, 11 proofs retired before submission and zero unknown sends.

| Retained metric | Result |
| --- | ---: |
| Completed eligible tickets | 146 |
| Eligible search work | 38,273,024 units |
| Elapsed time including drain | 1,815.487624 s |
| Effective FP8 rate, full wall | 21,081.401762 H/s |
| Search-call wall time | 17.143815 s |
| Expected work from durable scored accepts / full wall | 21,370.208467 units/s |

The original run used one assigned target. The updated [scorer](../../tools/fp8_accounting/submissions.py) keeps each witness in its original launch cohort. On a difficulty refresh, it checks the sender's witness, session, generation, job, payload digest and rechecked target against the search and peer records. It decodes the durable certificate and weights the acceptance at the submitted target. A send interrupted without an identity remains unresolved at run scope. Its timestamp or position in the log cannot establish a scored acceptance.

The source-bound [sender instrumentation](../../tools/fp8_accounting/record_submission.patch) applies to the measurement client. It records the binding after the existing candidate recheck and serialization. The peer still decides acceptance. The pre-instrumentation replay exception is restricted to the exact miner log with the single observed assigned target. The Linux release asset is unchanged.

## Where the proof pipeline spent time

The serial client emitted a validated witness before every proof. Joining those events to the launch meter identified all 58 full-run attempts, including warmup. The scored cohort had 50 attempts.

| Scored cohort | Count | Observed time |
| --- | ---: | ---: |
| Completed proofs submitted | 39 | 1,574.984 s in proof, median 38.270 s |
| Submission and response | 39 | 2.456 s, median 0.067 s |
| Proofs retired before submission | 11 | 193–215 s combined to retirement notice |
| First completed attempts immediately after worker start/restart | 9 | median 47.136 s |
| Other submitted attempts on the resident worker | 30 | median 38.1145 s |

Retirement bounds allow one second either way per attempt because the event timestamps have whole-second resolution. The two worker-state rows subdivide the 39 submitted proofs. They describe different jobs and cannot establish a causal speedup.

Across the **whole run**, the client accumulated 2,087.728 s in its proof timer. Subtracting the 45 submitted proof times leaves 269.865 s (rounding bound ±0.023 s) across 13 retirements, including worker teardown and restart. Only one periodic snapshot reported waiting for a job and two idle expirations were counted. The snapshots do not establish exact waiting time. Whole-run and scored-cohort totals have different boundaries.

The stock worker preloads the interpreter and imports at start. It constructs the device-specific prover lazily on its first proof and keeps it for subsequent proofs. This makes setup after retirement the first controlled comparison. Full-wall eligible H/s and separately credited expected work/s remain the metrics for any change evaluated on a live interval.

## Matched offline proof measurement on the RGB CPU

We replayed the first scored, durably accepted witness twice with the same stock native extension, proof inputs, device profile and four Rayon threads. The first call built the B200 prover. The second reused that instance. Each output was checked by a fresh stock peer-verifier process at the original share target.

| Same witness, one observation per arm | Cold worker | Resident worker |
| --- | ---: | ---: |
| Proof call wall | 47.820 s | 39.149 s |
| Timed native setup within proof call | 8.943 s | 0 s |
| Independent peer process wall, including startup and controls | 9.392 s | 9.234 s |
| Share-target validation / corrupt-proof rejection | pass / pass | pass / pass |

The native setup call accounted for 8.943 s. The observed difference between the two proof calls was 8.671 s. Public inputs matched the original certificate, and both freshly generated proofs verified. This sequential pair isolates a concrete setup cost. It does not measure new tickets, a pool rate, or the net benefit of retaining a worker when a job retires. That comparison must still charge cancellation, time until useful work resumes, and full-wall accepted work.

The guarded task completed in 106.929 s on the i9-9900K with a four-CPU quota, 14 GiB memory limit and zero cgroup swap. Peak CPU temperature was 72 °C and peak cgroup memory was 8.01 GiB. It made zero pool submissions. The unit exited successfully, its cgroup disappeared, and the compute roster was empty at release. Evidence manifest SHA-256 `38d112efe62ce625f400b1361864dcb7ea5428cbd80d89891d9b901ee240d25b`.

## Reproduction

Use the sealed run directory and the qualified V4 decoder with SHA-256 `ddd5f0340bab4106b35c0d209fc6ee0d30ab8393ffd389dd2c0e95ff9856b534`. Supply a new output directory. Recorded peer snapshots, credentials and raw hardware logs stay private.

```sh
python3 -B tools/fp8_accounting/replay.py "$RUN" "$NEW_OUTPUT" "$DECODER_DIR"
python3 -B tools/fp8_accounting/stages.py "$RUN"
python3 -B -m unittest discover -s tools/fp8_accounting -p 'test_*.py'
```

The retained score SHA-256 is `2df99d5ef3eb7c338404c248392e9a76455ed22730f2ddd8e6867e7e479c41f3`. The acceptance-join SHA-256 is `f5bdbc7b77b916c835df8bc0ed3f7b570a1b836444de92d34755fa4d93e3516d`.
