# Private Testnet2 single-prover GPU lookahead

Each arm used the same RTX 3080, four-thread stock prover, independent verifier, packed-warp search worker, hard cancellation and private peer. Each had a five-minute warm-up followed by 30 minutes of admissions and a measured drain. The candidate can retain one opening while the current proof runs.

| Measurement | Serial | Lookahead |
|---|---:|---:|
| Wall including drain (s) | 1822.385 | 1850.691 |
| Completed audited attempts | 152 | 292 |
| Eligible tickets | 152 | 292 |
| Eligible normalized work/s | 21,864.69 | 41,360.79 |
| Peer-credited expected work/s | 20,138.55 | 18,130.77 |
| Scored stale-proof events by time | 15 | 17 |
| Scored unknown acknowledgments | 0 | 0 |
| Other durable peer wires, whole run | 0 | 0 |
| Pending submissions at close | 0 | 0 |
| CPU seconds | 6912.3 | 7036.9 |
| Peak CPU temperature (°C) | 74.0 | 74.0 |
| Peak GPU temperature (°C) | 40.0 | 41.0 |
| Peer-accepted wires from the scored search cohort | 35 | 32 |
| Rejected acknowledgments | 0 | 1 |
| Scored stale acknowledgments | 0 | 0 |
| Accepted proof duration, median (s) | 38.774 | 39.012 |
| Host search call time (s) | 15.84 | 23.38 |
| Stock proof service time (s) | 1797.30 | 1836.56 |
| Search/proof overlap (s) | 0.00 | 17.71 |
| Ready events during scoring and drain (includes empty results) | 0 | 50 |
| Takes during scoring and drain (includes warm-up carry-in) | 0 | 34 |
| Peak buffered witness (bytes) | 0 | 42,553 |
| Maximum board-sample gap (s) | 1.16 | 1.17 |
| Peak cgroup memory, whole arm (GiB) | 8.28 | 8.27 |
| Mean GPU board draw (W) | 13.98 | 14.00 |
| Board coverage (s) | 1822.38 | 1850.69 |

Lookahead changed peer-credited work/s by -9.97% and eligible normalized work/s by +89.17% in this pair. Different live job histories and winner timing contribute to the observed difference. One pair cannot isolate the size of the effect.

Credited work uses accepted certificate bytes in the independent peer ledger and the assigned target. Eligible work counts verified eligible FP8 tiles at 16 × 16 × 1024 per ticket. The overlap measurement uses elapsed host search calls and the stock proof service interval, including waits. Power covers the selected board. The published release retains its existing serial default.

## Evidence

- A terminal manifest SHA-256 `e465bbf94e3cd0ce6752a400baef827840622d4679de7ec315923ce42054112f`.
- B terminal manifest SHA-256 `a70d5d31b8e465e756fc161266f2b798a28c85b120406515c1f7d66a971f9641`.

## Candidate buffer

During 1,800 seconds of scored admissions, the lookahead finished 49 openings. It passed 33 to foreground processing and discarded 16. The buffer held an opening for 1775.49 seconds within that window. Its peak witness payload was 42,553 bytes. The peak cgroup memory above includes the worker and prover.
