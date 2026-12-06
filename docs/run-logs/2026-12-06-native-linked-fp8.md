# Native FP8 search to verified certificate — December 6, 2026

One GeForce RTX 3080 and an Intel Core i9-9900K completed 7,000 distinct offline search attempts and **32 independently verified certificates in 30.41 minutes**. The test used Ubuntu 24.04, NVIDIA driver 580.178.04, one cold proof process per selected winner, a four-thread Rayon producer, four CPU equivalents, 14 GiB RAM, zero cgroup swap, and a 128-task limit. The configured board limit was 340 W. CPU, system and wall-outlet power were unmeasured.

## Measured interval

| Observation | Result |
|---|---:|
| Admission window / final drain | 1,800 s / 24.56 s |
| Distinct completed search attempts / disjoint 200-attempt batches | 7,000 / 35 |
| Search-phase attempts/s (26.434 s total) | 264.81 |
| Attempts/s over full wall, including proving, verification, overhead and drain | 3.837 |
| Official plain-proof target hits / batches without a hit | 106 / 3 |
| Distinct winners wrapped and independently verified / corruptions rejected | 32 / 32 |
| Certificate completions before 1,800 s / after drain, cumulative | 31 / 32 |
| Verified certificates per full-wall second | 0.01754 |
| Failed cycles / queued or in-flight at close | 0 / 0 |
| Pool submissions | 0 (pool accept, reject, stale and queue-to-pool latency inapplicable) |

| Latency (seconds) | Min | Median | P95 | Max |
|---|---:|---:|---:|---:|
| Cold setup and proving | 44.321 | 45.430 | 46.563 | 47.318 |
| Independent peer with controls | 8.811 | 8.984 | 9.244 | 9.312 |
| Complete certificate phase | 53.956 | 55.125 | 56.461 | 57.373 |
| Batch start through verified result, including controller observation | 55.286 | 56.447 | 58.442 | 59.464 |

Board telemetry averaged **12.48 W** over 1823.48 sampled seconds (1,750 samples, trapezoidal integration); the maximum sampled reading was 87.34 W. The GPU reached 39 °C and CPU package 73 °C. Short GPU bursts can fall between samples. The service used 6476.96 CPU-seconds and peaked at 8.12 GiB. Its CPU controller reported 9,567 throttled periods of 18,129, with 110.379 aggregate throttled seconds.

## What was exercised

Five successful original R4 quicks preceded the timed interval. Those quicks prove a retained witness. During the measured interval an external driver ran the unchanged GPU search binary on nonoverlapping seed ranges and checked the official target verdict, job, header, parent and hash of the emitted plain proof. The producer then took that exact witness. A fresh independent peer checked the resulting certificate and rejected its corrupted copy. The search CLI emits at most one witness per batch; 74 other local target hits were counted at the plain-proof stage only. The stock proof receipt carries a fixed fixture description. The actual source of each witness was verified by matching the GPU output bytes, producer input bytes and witness digest in that receipt.

Fixture job SHA-256 `3eaed6f0d3e5350f819a1fc61375bf01a4c2f9822a1d2d48b36e4ceede76238e`, compact network target bits `0x1e010000`, search tile 16×16×1024. Each attempt is keyed by job, batch seed and within-batch ordinal. Measurements apply to this target and serial workload; no pool job expiry, submission or accepted-work credit was simulated. There is no protocol-effective H/s or customer profitability estimate.

Executed source archive SHA-256 `467b6f0504b514716105d3b66169000735198bf08497c3ec183e51edfbf80e00`. The measured binaries are retained reproducible Arm A outputs from the R4 qualification. The published archive `6db8ec9d887ac5e9f7bd629e406c9f630350b0475da6c0044c1b010177d5879b` has unchanged execution components; its differences are the sanitization test and checksum indexes. This interval did not reinstall or rebuild the release.

[Aggregate data](data/2026-12-06-native-linked-summary.json) · [Per-cycle observations](data/2026-12-06-native-linked-cycles.csv) · [Native performance issue](https://github.com/Zombiekilla25/project-sidecar/issues/12)
