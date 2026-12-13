# Performance and hashrate

## RTX 3080 mining baselines — December 6, 2026

Both measurements used one 10 GiB RTX 3080 on Ubuntu 24.04 with a Core i9-9900K. The two protocols define different work units.

| Network and algorithm | Backend and settings | Scored wall | Measured rate | Pool evidence | Mean board W | Peak GPU |
|---|---|---:|---:|---|---:|---:|
| Current PRL mainnet, PearlHash | SRBMiner-MULTI 3.9.3, 220 W cap, 2 CPU equivalents | 1,800 s | 109.00 TH/s miner-reported, time-weighted | 17/0/0 backend acknowledgments. Independent pool rate and counts unavailable. | 209.66 | 69 °C |
| Private Testnet2, Pearl V4 FP8 | Native packed-warp policy audit, 340 W cap, four CPU equivalents/four proof threads | 1,815.49 s | **21,081.40 effective FP8 H/s**, full wall | **37** independently matched accepts, 2 rejected submissions. Difficulty-equivalent estimate **21,370.21 work units/s**. | 13.88 | 40 °C |

For Testnet2, 146 eligible completed tickets contributed 38,273,024 tile-work units. Search dispatches used 17.144 seconds, yielding 2,232,468.39 FP8 H/s on that narrower denominator. The full-wall rate includes proving, job changes, network waits and 15.488 seconds of drain. The miner recorded 11 local stale proofs by event time. Share acceptances are matched by wire digest to new records in the private pool ledger. The pool classified both rejected submissions as stale. There were zero unresolved submissions at close. The pool estimate depends on sampled share luck. [Ticket accounting and offline comparison](run-logs/2026-12-06-testnet2-ticket-accounting.md) · [Current-PRL score](https://github.com/Zombiekilla25/project-sidecar/pull/59)

The [submission reconciliation and proof timing report](milestones/2026-12-06-testnet2-accounting.md) replays all 43 acceptance joins and profiles the 50 scored proof attempts.


On the same RTX 3080 and four CPU threads, the experimental resident producer completed 37 independently verified offline certificates in 1827.48 s. The [matched proof report](run-logs/2026-12-06-native-resident-prover.md) compares identical witnesses, time and power with the fresh-producer baseline.

The [hardware benchmark ledger](hardware/README.md) records individual hardware runs, timing windows, power observations and interrupted attempts.

The [Live worker-retirement A/B](milestones/2026-12-06-testnet2-retirement-ab.md) measured 28,544.10 and 26,652.70 full-wall effective FP8 H/s for hard cancellation and bounded discard. Keep hard cancellation as the default. This candidate did not improve both primary live metrics in the controlled pair.

### Native FP8: single-prover lookahead and stock CPU thread scaling

The [merged lookahead comparison #75](https://github.com/Zombiekilla25/project-sidecar/pull/75) used the same single RTX 3080, four-thread stock prover, independent verifier, packed-warp search worker, hard cancellation and private peer. After 300 s warm-up each, 1,800 s admissions plus drain yielded:

| Metric | Serial | One-opening lookahead |
|---|---:|---:|
| Full scored wall with drain (s) | 1,822.385 | 1,850.691 |
| Audited eligible attempts/tickets | 152 | 292 |
| Eligible normalized work/s | 21,864.69 | 41,360.79 |
| Independently credited expected work/s | 20,138.55 | 18,130.77 |
| Accepted / rejected / stale / unknown acknowledgments | 35 / 0 / 0 / 0 | 32 / 1 / 0 / 0 |
| Scored stale-proof events | 15 | 17 |
| Search call time (s) | 15.84 | 23.38 |
| Search/proof overlap (s) | 0 | 17.71 |
| Mean board W | 13.98 | 14.00 |
| Peak GPU / CPU temperature (°C) | 40 / 74 | 41 / 74 |
| Peak cgroup GiB | 8.28 | 8.27 |

Eligible work rose 89.17%; peer-credited work fell 9.97%. Different live job histories and winner timing limit causal inference from one sequential pair. No pending submissions or other durable peer wires at close. Keep serial as default. Source SHA-256 `68c6d14eb2cd146a56708b025f9a8177f060eb2550145406ae99a5bba40387f5`; terminal manifests A `e465bbf94e3cd0ce6752a400baef827840622d4679de7ec315923ce42054112f`, B `a70d5d31b8e465e756fc161266f2b798a28c85b120406515c1f7d66a971f9641`. [Full measured result](https://github.com/Zombiekilla25/project-sidecar/issues/12#issuecomment-7466017439). Neither eligible work nor this losing credited-rate comparison replaces the historical accepted-work scaling graphic.

The separate [stock CPU thread comparison](https://github.com/Zombiekilla25/project-sidecar/issues/12#issuecomment-7467182061) used one Core i9-9900K on Ubuntu 24.04, one stock prover, three matched distinct witnesses and independent verification. Four to six Rayon threads/CPU equivalents reduced complete offline wall time from 154.80344 to 116.02208 s (1.162765 to 1.551429 verified proofs/min, +33.43%). Both arms verified 3/3 fresh certificates and refused 3/3 corrupt variants. Cold proof was 48.917 vs 35.361 s; resident proofs were 38.624/39.035 vs 28.290/28.827 s; CPU time 575.11 vs 614.11 s, peak cgroup memory 8.05 vs 8.16 GiB and peak package temperature 71 vs 73 °C. Both used a 14 GiB limit and zero cgroup swap; CPU/system power was not measured. No pool submissions or sustained live gain follow from this offline result. Native library SHA-256 `4b80ba1e09fdf319210608c3866ef283cbd6c1fa6915d60d93cf4160529c33bc`; manifests `cbc2708353b8f7eaadd6ff309898776f4c8e5fb86fcbc8bfabe2ad8434d8f364` and `f46cdaecc0c761abdfbafa8898a2686a9ec45fcb1a275e0444ff55f6e61176bb`. Detailed ledger/trace review continues in [draft #79](https://github.com/Zombiekilla25/project-sidecar/pull/79).

## Expanded hardware coverage — December 6, 2026

The ledger records measured runs, not a claim of support for every inventoried card. The RTX 3070 8 GiB and RTX 3060 12 GiB each passed 72 raw arithmetic blocks (36 scored policy/batch cells) on Ubuntu 22.04. Matched full-reload to persistent-compact fixture evaluation rates improved by 25.62% and 102.96%, respectively; these short timed blocks do not measure mining throughput or sustained efficiency. An off-host CPU proof attempt stopped at the existing thermal guard before producing a proof. See the [ledger and exact inputs](hardware/README.md).

| Hardware or platform | Current coverage | Outstanding measurement |
| --- | --- | --- |
| RTX 5060 / native Windows | Toolchain inventory and staged installer; five scripts parsed. Compile-only launcher passed 25/25 portable tests, including truncated/wrong-target ELF controls ([source milestone](https://github.com/Zombiekilla25/project-sidecar/issues/11#issuecomment-7460915809), commit `785cf05622eb2eb0afa649fe4850c58168c5224b`). | Verified x64 CPython 3.12.10 ran on the host and the empty bounded Job Object was checked ([host milestone](https://github.com/Zombiekilla25/project-sidecar/issues/11#issuecomment-7461776632)). Native compilation awaits advancing CPU-package telemetry and fresh admission; installer lifecycle remains unqualified. No GPU runtime result. |
| AMD Navi 23 / selected RX 6600 XT | CPU-model single-row-crossing addressing differential: 66,205/66,205 matched, including 7,688 new-branch cases; 1.344 s bounded unit, zero device calls. | Target compiler and continuous slot/cable envelope; no GPU ISA, mining rate or loaded power measured. |
| Other available NVIDIA devices | [Merged hardware ledger](hardware/README.md): completed RTX 3060 Ti current-PRL baseline; separate RTX 3060 8 GiB, 12 GiB and RTX 3070 completed current-PRL baselines (merged ledger PR #76); earlier partial RTX 3060 12 GiB and RTX 3070 current-PRL observations; retained RTX 3070 private FP8 result and historical one-share RTX 3060 private FP8 canary. | Remaining model-specific sustained rates, independent mainnet pool observations and exact-package qualification. |
| FK33 | Matched production-target 150 MHz route passed; separate V3 host/RTL simulation matched 66 digest/target results (43 hits, 23 misses), with 20 transcript replays. No physical rate. [V3 result](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7461059000). [Route result](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7459466034). | Current authenticated per-board or aggregate workload measurements; native ES1 compatibility and restoration for new images. |

The active test inventory excludes hardware not owned. These coverage statuses are not additional benchmark samples. The historical private Testnet2 graphic is preserved; a separate live proof-thread comparison is now featured.

## RTX 3080 native FP8, one 30-minute offline window

The GPU searched 7,000 distinct attempts; the CPU proved 32 emitted winners, and the independent peer verified all 32. Full-wall rates including the 24.56-second drain were 3.837 attempts/s and 0.01754 certificates/s. Active-search throughput was 264.81 attempts/s. Pool submissions were zero. The [linked-witness report and raw numeric summaries](run-logs/2026-12-06-native-linked-fp8.md) document the target, timing, power and limits. Historical private-pool measurements below use different work and denominators.

## R4 installed offline quick — December 6, 2026

The exact R4 internal archive passed one installed offline quick on Ubuntu 24.04 x86-64 with one RTX 3080. These measurements apply only to that archive and validate the bounded fixture/proof path, not sustained mining or pool operation. A later test-only sanitization successor is not covered by these results.

| Measurement | Result | Scope |
| --- | ---: | --- |
| Arithmetic agreement | 33,920/33,920 words | CPU/CUDA fixture comparison |
| Fixture search | 200 attempts in 0.7152 s (279.63 attempts/s) | One fixed offline fixture; not pool-effective H/s |
| Cold setup and proving combined | 48.4086 s | One fresh proof; setup and proving are not timed separately |
| Independent verification | 9.6465 s | Fresh verifier; included within complete proof-phase window |
| Complete proof phase | 58.8592 s | Includes wrapper and receipt overhead; not a simple sum of adjacent rows |
| Service quick observation window | 60.889 s | Full service quick window; not a mining interval |
| Corrupted-proof control | Rejected | Negative verification control |
| Pool submissions | 0 | Offline fixture; acceptance metrics do not apply |

The R4 archive also passed clean-user installation/setup and installed check/config/status. Its managed uninstall passed separately after the quick run. The quick run does not establish sustained mining throughput, public-pool compatibility, profitability, or qualification of another GPU model. Effective H/s remains unqualified until protocol accounting is demonstrated for the exact runtime. No whole-system power result is claimed. See the [dated qualification summary](run-logs/2026-12-06-linux-beta-r4-qualification.md) and [issue #12](https://github.com/Zombiekilla25/project-sidecar/issues/12).

## RTX 3080 development baseline

The internal R3f package completed one private Testnet2 phase lasting **780.8505 seconds (13.01 minutes)** on a single RTX 3080.

| Measurement | Recorded result | Measurement window and meaning |
| --- | --- | --- |
| Average search rate | **39.15 attempts/s** | 30,568 completed CUDA attempts divided by the full 780.8505-second private phase; not active-kernel throughput |
| Independently verified private-pool accepts | **12 accepted, 0 ledger rejects** | 13.01-minute phase; equivalent observed rate of 55.32 shares/hour, not an hour-long sustained result |
| Mean proof-build time | **43.26 seconds** | Reported proof-generation latency |
| Median queue-to-verified-ack time | **79.16 seconds** | Includes queueing and downstream processing; not pure proof time |
| Average selected-GPU board power | **105.01 W** | 87.42 kJ over a separate 832.488-second observer window, including setup/teardown |
| Peak selected-GPU temperature | **62 °C** | Same board telemetry; CPU and whole-system energy were not measured |

The private phase also recorded nine stale-proof cancellations and eleven stale-search dispositions. Those are separate from the zero pool-ledger rejects. Shares/hour depends on share difficulty and cannot rank different configurations without matched targets or a validated normalization. Twelve acceptances provide a preliminary observation with limited precision.

The public summary does not identify the CPU model and proof-thread configuration, so this record is not a controlled GPU-only hardware comparison.

Sources: [private qualification and latency](https://github.com/Zombiekilla25/project-sidecar/issues/12#issuecomment-7356333496); [energy and temperature addendum](https://github.com/Zombiekilla25/project-sidecar/issues/12#issuecomment-7356401223).

### Separate offline search fixture

A different fixed-work RTX 3080 fixture completed **2,048 M64×N64×K1024 attempts** in **41.839 seconds of active search**, or **48.95 attempts/s**. Across the full **44.364-second observer window**, the same count is **46.16 attempts/s**.

This fixture submitted no mining shares. Its rate is not a measured improvement over the private-mining run above. [Original fixed-work result](https://github.com/Zombiekilla25/project-sidecar/issues/12#issuecomment-7356914287)

## Current PearlHash mainnet — external backend diagnostic, December 6, 2026

Merged [PR #50](https://github.com/Zombiekilla25/project-sidecar/pull/50) adds a separate SRBMiner-MULTI 3.9.3 backend to the published Linux source CLI (base archive SHA-256 `6db8ec9d887ac5e9f7bd629e406c9f630350b0475da6c0044c1b010177d5879b`). This mode is not in the published beta. It is distinct from the native FP8 engine.

The first guarded live attempt on one RTX 3080 / Ubuntu 24.04 stopped at the 90-second observation deadline before warm-up; the service ran 102.460 s. Its 80 owned GPU-board samples peaked at 72 °C and 296.28 W. Both pool-side boundary requests succeeded at HTTP level but did not return the worker or timestamped chart points; no zero-share inference is justified. Cleanup released the process and GPU. [First attempt](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7458173485)

A subsequent bounded console diagnostic on the same GPU model and backend connected to Kryptex, displayed 123.56 TH/s and logged one accepted-share acknowledgement from the backend. The initial parser missed the actual output labels, causing the observation stop. The corrected adapter at commit [`e7d35e1`](https://github.com/Zombiekilla25/project-sidecar/commit/e7d35e1e8b5816ff76dd321d856a5e0f6c57def0) passed 16 focused tests. A separate five-minute warm-up plus 30-minute measurement was staged. [Diagnostic and correction](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7458280904)

### Corrected live observation and guard stop

The staged measurement was attempted on one RTX 3080 under Ubuntu 24.04 with SRBMiner-MULTI 3.9.3 and the corrected adapter (commit `e7d35e1`, reported adapter digest prefix `7d1bf62b`). The combined GPU identity, power and 75 °C safety guard stopped it before the five-minute warm-up completed.

| Measurement | Result | Scope |
| --- | ---: | --- |
| Service interval | 142.046 s | Ended before the planned scored interval |
| Backend-reported warm-up rate | 121.665 TH/s median | 12 aggregate samples; range 120.89–123.23 TH/s |
| Accepted-share acknowledgments | 3 | Backend console; not independently reconciled |
| Peak sampled GPU board power | 296.71 W | Not average board or system power |
| Last retained valid GPU temperature | 74 °C | Failing sample unavailable; exact stop predicate unknown |

Kryptex boundary queries returned HTTP 200 but no matching worker or timestamped points. Pool rate, reconciled accepts/rejects/stales, sustained hashrate and efficiency remain unavailable. Cleanup released the owned process and GPU. No clocks or power limits changed. See [live observation](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7458357744).

The subsequent guard-diagnostics revision (reported commit `4da2e43`) recorded individual predicates and the failing sample when available; **17/17 focused offline tests passed**. At that stage a lower-load configuration with readback and restoration was still required. The following completed 220 W run supplies the subsequent physical measurement; the 75 °C guard remains in force. [Qualification disposition](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7458388976).

These are partial external-backend live observations, not a sustained mean, pool-observed rate, reconciled share count, efficiency score or native FP8 measurement. They do not support a like-for-like replacement of the historical private Testnet2 scaling graphic.

### Completed 220 W baseline — December 6, 2026

The later scored interval completed on one RTX 3080 10 GiB / Ubuntu 24.04 using SRBMiner-MULTI 3.9.3 (2% backend fee) and the 220 W cap. The earlier warm-up stop above remains historical. The [merged hardware ledger record](hardware/measurements.json) identifies the source as `9aaf7241e44bddf07954d4dc43cfa76be9a6d5dc165e81fcf210a6cb9b7e0fe5`; see [PR #59](https://github.com/Zombiekilla25/project-sidecar/pull/59) and [issue #49](https://github.com/Zombiekilla25/project-sidecar/issues/49).

| Measurement | Result |
| --- | ---: |
| Warm-up / scored / entire adapter run | 300 / 1,800 / 2,160.632 s |
| Miner-reported time-weighted rate | 108.997 TH/s |
| Rate coverage | 1,790.186 s (99.45%, 153 reports) |
| Scored backend accept/reject/stale acknowledgments | 17 / 0 / 0 |
| Full-run backend accepts | 19 |
| Mean GPU-board power | 209.663 W (1,799.243 s coverage) |
| Peak GPU temperature | 69 °C |
| Approximate miner-reported rate per board watt | 0.520 TH/s/W |

Reconnects occurred. No matching pool worker/chart was returned by the boundary queries; independently pool-confirmed counts and rate remain unavailable. Whole-system power was not measured. The scoped jobs exited successfully and the original 340 W cap was restored. No higher-power arm completed in this receipt. This is a current-mainnet external-backend baseline, not a native FP8 hashrate, a matched power-sweep comparison, or evidence of FPGA/distributed speedup. The published beta remains unchanged.

## Reporting Pearl FP8 hashrate

The official FP8 implementation defines a work-accounting convention: a complete eligible dense launch receives `m × n × k` effective work units, derived from the committed lottery tiles. A rate can then be calculated as:

```text
effective H/s  = completed eligible work / elapsed seconds
effective TH/s = completed eligible work / (elapsed seconds × 10^12)
```

See the pinned official [accounting implementation](https://github.com/pearl-research-labs/pearl/blob/c813f7f263021a7e99354a25977c7f2a9e3e1d7a/miner/vllm-miner/src/vllm_miner/mining_config.py) and [miner documentation](https://github.com/pearl-research-labs/pearl/blob/c813f7f263021a7e99354a25977c7f2a9e3e1d7a/miner/vllm-miner/README.md).

Before Sidecar displays this rate, its exact protocol version, geometry, distinct completed lottery tiles and completion counters must be checked against that convention. The cited official runtime uses Hopper/Blackwell profiles; it does not qualify Sidecar's Ampere implementation. Older fixture accounting and private share counts have not been validated as that effective TH/s measure.

A MAC microbenchmark or advertised GPU TFLOPS figure does not supply the completed mining-work numerator. Pool-dashboard units and target semantics must also be verified before comparing against another miner's displayed rate.

## Baseline for the corrected beta

Collect the first preliminary one-GPU baseline during the already-needed corrected-package qualification. Prefer existing counters and retained logs; do not create a separate lengthy benchmark campaign as a new release prerequisite.

Record:

- Exact package/runtime and protocol versions, GPU model, CPU model, proof-worker/thread settings, driver/toolchain and work geometry.
- Full mining wall time and final drain time; separately label active-search and power-observation windows.
- Unique completed attempts, candidates, completed proofs, independently verified proofs, pool-reconciled accepts/rejects, stale cancellations and work still pending.
- Validated effective H/s only after the source-bound accounting review; otherwise report the measured attempts/s and mark effective H/s unqualified.
- Proof throughput and latency, accepted counts and duration, and normalized accepted work only when the actual per-job targets and weighting formula are validated.
- GPU-board watts/energy and peak temperatures; CPU or whole-system power only where measured.

The first report should identify the artifact and configuration beside the numbers. Additional GPUs, other models and longer stability comparisons can follow without delaying the initial baseline.

Track the measurement and optimization work in [issue #12](https://github.com/Zombiekilla25/project-sidecar/issues/12). Current release readiness is on the [homepage](../README.md).

## Earlier component notes

The previous benchmark page included historical FPGA runtime and offline PCIe implementation notes. Those records are preserved in [the prior version](https://github.com/Zombiekilla25/project-sidecar/blob/b44985dd8bd0a1c2390136ec9d735a8ddc4dfd94/docs/benchmarks.md). Current FPGA qualification is tracked separately in [issue #4](https://github.com/Zombiekilla25/project-sidecar/issues/4).

### December 6 — additional RTX 3060 8 GiB current-PRL baseline

One RTX 3060 8 GiB on Ubuntu 22.04.5, official SRBMiner-MULTI 3.9.3 (SHA-256 `a66cb7eabe2ef1d75d97b16be8e9bfac2740e533d04966288f4158101ad69314`), existing 170 W cap. Five-minute warmup and completed 1,800 s scored interval; first-to-last owned sample 2,157.707 s. Time-weighted miner display 54.4367 TH/s over 1,780.614 s (98.92% coverage); board mean 145.842 W over 1,798.553 s, 61 °C peak. Backend accepted count increased from 3 to 12 (nine scored accepts); rejected/stale deltas, independent pool worker rate/counts and whole-system power unavailable. Exit 0 and unchanged cap, with clean release. Evidence SHA-256 `ba6df45c8c3387ed838538a2988b5530965b4b7647c015d5ce1e70861771e2d3`. [Per-device ledger PR #76](https://github.com/Zombiekilla25/project-sidecar/pull/76) is merged; this is external mainnet mining, not native FP8 or exact-package qualification.

### December 6 — RTX 3060 12 GiB completed current-PRL retest

One RTX 3060 12 GiB on Ubuntu 22.04.5, official SRBMiner-MULTI 3.9.3 (SHA-256 `a66cb7eabe2ef1d75d97b16be8e9bfac2740e533d04966288f4158101ad69314`), existing 170 W cap. Five-minute warmup and completed 1,800 s scored interval; first-to-last owned sample 2,157.708 s. Time-weighted miner display **55.2346 TH/s** over 1,740.612 s (96.70% coverage); mean GPU-board draw 156.254 W over 1,798.765 s, peak 72 °C. Backend accepts increased from 3 to 10 (seven during scoring); rejected/stale deltas, independent pool worker rate/counts and whole-system power unavailable. Exit 0 and clean GPU handback. Evidence SHA-256 `eb1a7b7a88877d3b8b5952966ec75ca5bf1d391d295cd5e056dad8e361048783`. [Terminal milestone](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7465664147) · [Per-device ledger PR #76](https://github.com/Zombiekilla25/project-sidecar/pull/76) (merged). The earlier SRBMiner 3.9.0 partial and historical native one-share canary remain separate. This is external-backend mainnet mining, not native FP8 or exact-package qualification.


### December 6 — RTX 3070 8 GiB completed current-PRL retest

One RTX 3070 8 GiB on Ubuntu 22.04.5, official SRBMiner-MULTI 3.9.3 (SHA-256 `a66cb7eabe2ef1d75d97b16be8e9bfac2740e533d04966288f4158101ad69314`), existing 220 W cap. Five-minute warmup and completed 1,800 s scored interval; first-to-last owned sample 2,157.334 s. Miner time-weighted **66.745947 TH/s** over 1,770.537 s (98.36% coverage), mean board power 80.169 W over 1,799.214 s, peak 52 °C. Thirteen backend accepts; rejected/stale totals, independent pool rate/counts and whole-system power unavailable. Cap unchanged and clean handback. Evidence SHA-256 `ba1e6618f8051efc7589d472f51696e2d22ef2c7b03859b2cc76b67305eb4e0a`. [Terminal milestone](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7466238503) · [Merged ledger #76](https://github.com/Zombiekilla25/project-sidecar/pull/76). Prior 3.9.0 partial retained. This is not native FP8 or exact-package qualification.

## December 6–7 UTC — native FP8 serial live proof-thread scaling

One RTX 3080 10 GiB and Core i9-9900K, Ubuntu 24.04, private Testnet2 V4, native packed-warp SM86, serial stock prover. Five-minute warm-up and 1,800 s scored admissions per arm plus drain; four search threads in both arms, fixed 16×16×1024 tile, 340 W existing board cap and 14 GiB cgroup. Compare historical four-thread control against six proof threads. Both use exact matching runtime `8ad6072066c21e6aa35a76d104db31c1016db84b2540ec9a03f8ebb0435d2420`, stock extension `4b80ba1e09fdf319210608c3866ef283cbd6c1fa6915d60d93cf4160529c33bc` and search worker `44f8b7dd35435a644f2a139168a26be42a534e0a6783149072d5f76ae0c2ffde` SHA-256. Source digests differ: control `68c6d14eb2cd146a56708b025f9a8177f060eb2550145406ae99a5bba40387f5`, candidate `83beb6563aac8b4d3854c2f69e8cb784ff565dd204b94e31976311518380b18a`.

| Metric | 4 proof threads | 6 proof threads |
| --- | ---: | ---: |
| Full scored wall including drain (s) | 1822.384987 | 1801.915585 |
| Independently credited expected work/s | 20138.552095 | 28514.250844 |
| Eligible normalized work/s | 21864.692851 | 35933.741029 |
| Independently credited shares | 35 | 49 |
| Reject/stale/unknown acknowledgments | 0/0/0 | 0/0/0 |
| Median accepted proof (s) | 38.774 | 29.655 |
| Mean GPU board watts | 13.977 | 14.780 |
| Peak GPU temperature (°C) | 40 | 41 |

Credited rate gain from unrounded values: **41.59%**. Candidate: 247 eligible tickets, 13 retired proofs, no unresolved sends, 9950.35 CPU s, 74 °C CPU peak, sampled cgroup peak 8.28 GiB, 1.19 s maximum board sampling gap. Whole-system power and active-search time for the candidate are not reported. Prior candidate attempt failed witness recording before scoring and is excluded; fresh scored run had zero meter errors and released resources. Evidence SHA-256 control `e465bbf94e3cd0ce6752a400baef827840622d4679de7ec315923ce42054112f`; candidate `6e8d5b25ecac8cc2a50454871d61af0120b9092b75641db5fd5f3e1944148259`. One window per configuration; job/retirement exposure can differ; reverse-order replication remains outstanding. No independent public-pool, distributed-host or FPGA improvement, shipping-default change or system efficiency claim. [Issue evidence](https://github.com/Zombiekilla25/project-sidecar/issues/12#issuecomment-7468392905) · [Pinned worker ledger](https://github.com/Zombiekilla25/project-sidecar/blob/0c3d2572bea54365a9d4726b3061cddb31b507a6/docs/hardware/measurements.json) (PR #79 still under review). The historical one-versus-three GPU illustration remains a separate comparison.

### Separate eight-thread offline follow-up

Three matched stock witnesses at eight threads passed independent verification and all six corrupted-proof/block-target controls. End-to-end from first proof entry through verifier and drain: 99.424 s versus 116.02 s at six threads; 1.8104 versus 1.5514 verified proofs/min (+16.7%). Cold 29.441 s (6.524 s setup), resident 24.208/24.536 s, independent verification 6.869/7.143/6.677 s. Candidate peak 8.271 GiB and 73 °C, 689.37 CPU s, 4.56 s throttling. Evidence seal `161528488e3fa3a29d829a39985e522b185452d4dc7ceb06db0ef6aa6bb61247`; exact build identity and worker ledger review pending. No live rate is inferred from the offline trial; the separate completed live follow-up follows below. Separate six-thread diagnostic trace (two verified proofs, four negative controls) attributed 4.664/4.703 s to recursive Poseidon Merkle tree construction within 6.119/5.923 s wire commitment; trace seal `dbe8058348797cc9013fffd076607cdfc276a6d0d7e5403d82e1af90d885db79`. Not an FPGA acceleration result.


### Eight-proof-thread live research follow-up (December 7 UTC)

[Public result and evidence](https://github.com/Zombiekilla25/project-sidecar/issues/12#issuecomment-7469006689). One RTX 3080 10 GiB + Core i9-9900K, Ubuntu 24.04, native FP8 private Testnet2 serial research path, four search threads, one stock prover; five-minute warm-up and 1,800 s scored admissions plus drain, dense 16×16×1024 geometry and same scoring rule. First eight-thread controller refused the old six-thread CLI condition before endpoint login or scoring (child exit 2, service exit 1). The corrected controller verified manager and producer eight-thread settings; four search threads unchanged. Exact eight-thread source/runtime/worker digest has not yet been reconciled into the worker ledger, so this is not a binary-identity or release qualification claim.

| Metric | 4 proof threads | 6 proof threads | 8 proof threads |
| --- | ---: | ---: | ---: |
| Credited expected work/s | 20,138.552095 | 28,514.250844 | 41,299.12 |
| Eligible normalized work/s | 21,864.692851 | 35,933.741029 | 48,570.05 |
| Scored through drain wall (s) | 1,822.385 | 1,801.916 | 1,802.68 |
| Independent accepts | 35 | 49 | 71 |
| Reject/stale/unknown ACKs | 0/0/0 | 0/0/0 | 1/0/0 |
| Median accepted proof (s) | 38.774 | 29.655 | 22.012 |
| Mean GPU board W | 13.977 | 14.780 | 17.31 |
| Peak GPU °C | 40 | 41 | 43 |

Eight-thread gain calculated from reported values (eight-thread rate rounded): **+44.84% vs six and +105.07% vs four**. Eight-thread run: 334 completed search attempts, 10 retired proof events, accepted proof range 20.901–28.685 s, CPU peak 77 °C, sampled cgroup peak 8.37 GiB, 13,214.3 CPU s and 115.0 s throttling. Board power sampled over 1,802.7 s, maximum gap 1.22 s; system power and active search duration unavailable. Accepted ten-minute starting-search cohorts 24/25/22 (six-thread 17/17/15), last includes drain. Independent scorer joined each wire to a new durable peer entry with originating job, header, encoded target and geometry. Terminal manifest SHA-256 `a55eb0bf2349a79178ef9ef597baf13df23761f8b6b17f9c6f07904e98c7af87`. One window per setting, varying job/retirement exposure; reverse-order replication and exact build reconciliation pending. Not a claim of released-package performance, public-pool acceptance, distributed/FK33 acceleration, or system power efficiency. The generated ledger remains worker-owned in [draft #79](https://github.com/Zombiekilla25/project-sidecar/pull/79); this table records the completed observation pending its source-bound row. The original same-rig one-versus-three GPU result remains separate.


### Campaign handback and replication disposition (December 7 UTC)

The [closed campaign update](https://github.com/Zombiekilla25/project-sidecar/issues/12#issuecomment-7469547102) records all 11 benchmark units exited, absent cgroups, empty compute roster, scoped locks free, and the original 340 W RTX 3080 cap at 01:34:09 UTC. Campaign manifest SHA-256 `269fdfc3103e20135fc66adfb8a22151b670c8bf7f7f88c997a4c6171dface58`. The reverse-order six-thread trial was stopped at 347.948 s (SIGTERM) at the owner's change of priority to current-PRL FK33; clean postflight reported. No full score or final peer-ledger join, so no replicate rate or new comparison. Prior measured rates and chart unchanged. Exact eight-thread build identity and source-bound ledger row still pending.

Paired cold/resident stock traces attributed 4.664/4.703 s at six threads and 3.936/4.439 s at eight to recursive ordinary Poseidon Merkle tree construction; verified proofs and corrupt-proof/target controls passed. Two size-only traces: 135 columns, degree 131,072, rate bits 3, cap height 4, unblinded, 1,048,576 rows and 1,132,462,080 bytes of uncompressed row payload. The payload must be retained for later openings; any proposed offload must charge actual transfers and verification. No physical FPGA speedup or sustained mining rate is inferred.

## December 7 UTC — current-PRL offline CPU tile reference (FK33 research)

| Hardware / backend | Scope and outcomes | Rate / time | Limits |
| --- | --- | --- | --- |
| One Core i9-9900K, one CPU allocation, 2 GiB, zero swap; stock V3 offline reference | Five distinct 128×64×2048/rank-128 committed pairs, 256 legal tiles each, 1,280/1,280 classification parity with independent dense kernel; 610 diagnostic positives, zero recorded-target hits; all 1,280 proof constructions and stock verifications included in second rate | 1,849.86 candidate tiles/s classification; 1,086.96 tiles/s through proof construction and verification; 1.178 s summed verified job intervals, 1.23 s interpreter wall; 33,092 KiB peak RSS | OS/exact build, separate warm-up, power, temperatures and external shares not supplied; no network; not native FP8 or mainnet hashrate |

Evidence SHA-256 `66927b25729e0a09b251f7648f3063dce8884f82e3f346c0eb8b2852fe0acb26`. The two rates exclude interpreter startup. This is an offline research comparator rather than a standalone CPU mining qualification or proof of FPGA acceleration. See [full stage timings and PHK 0306 qualification](qualification-progress.md#december-7-utc--seeded-b-generator-phk-0306-paired-host-fixtures-and-cpu-reference). Existing generated hardware ledger and worker-owned draft #79 are unchanged; exact-source reconciliation remains pending.

## December 7 UTC — optimized current-PRL CPU tile sweeps

[Public evidence and limitations](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7485944563). Offline Core i9-9900K, native batched keyed BLAKE3 / rank-128 noise, stock V3 digest/verdict/proof checks; separate from native FP8, external SRBMiner and physical FK33.

| Scope | Baseline / candidate | Counts and time | Limits |
| --- | --- | --- | --- |
| Matched five-pair classification, single CPU reference | 1,849.86 → 71,893.84 candidate tiles/s (38.86×) | Both roots and all 1,280 ordered digests and verdicts matched | Job interval rate, not full-process rate; exact optimized duration not restated |
| Matched all-proof construction and stock verification | 1,086.96 → 2,487.06 candidate tiles/s (2.29×) | Same five pairs / 1,280 decisions | Every proof constructed and verified, not pool work |
| Separate sustained one-core process | 67,385.34 candidate tiles/s | 2,361,856 tiles / 9,226 fresh pairs, 35.05 s full wall, one independently checked rotating proof per pair, 28,088 KiB peak RSS | Zero archived-target hits, zero pool submissions |
| Separate four-core resident-B, fresh-A full 256-offset sweep | 302,245.93 candidate tiles/s (worker-reported) | 8,388,608 tiles / 27.754 s full wall as reported; 32,768 rotating official verifier checks; zero archived-target winners or shares sent | Both orderings of each matched arm used identical matrix identities; not a matched one-vs-four-core scaling comparison |

Matched evidence SHA-256 `5d1d5494de6640822f7bdd902f94c4eab65443e8928a4fa52dcea0f3c21a03cf`; sustained one-core seal `6eb1d3743c06cf4bc76e69a2919d15a5dfd165880190227b543cfab0f27649a7`. The [later worker evidence](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7486025657) supplies the four-core run manifest SHA-256 `638e718c55e033005c32e170e557af9a19084fc03deafc44c963356f5095ed45`, 100.32 CPU-seconds, 97.16 MiB peak cgroup memory, 67 °C peak sampled package temperature and zero cgroup swap; exact OS/build, separate warm-up/active duration and measured watts remain unspecified. Durations and rates are reported at rounded precision. No standalone CPU mining qualification, no measured FPGA mining performance, and no change to the native FP8 graphic. Generated hardware ledger remains under worker review (#79); this table records the completed offline observations pending source-bound reconciliation.

## December 7 UTC — matched resident-B and CUDA rank-folding research

[Worker-published comparison](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7486025657). Offline current-PRL native candidate tiles, not native FP8 or external SRBMiner mining. Fresh A commitments and all 256 legal offsets per matrix; B reused within a fixed job.

| Hardware / comparison | Full-process tile rate | Scope / correctness |
| --- | --- | --- |
| Core i9-9900K, one physical core, rebuild B → resident B | 71,625 → 85,016 tiles/s (+18.70%) | Forward/reverse matched arms, same 1,536 matrix nonces; ordered commitments and sampled digests agreed across eight arms |
| Resident B, two / four physical cores | 157,563 / 280,134 tiles/s | Same matched campaign; distinct from the subsequent 302,245.93 tiles/s four-core window |
| One host core, CPU-only → CPU + one RTX 3080 CUDA dense rank folding | 89,899 → 132,455 tiles/s (+47.34%, from rounded reported rates) | Reverse-order matched arms; CPU generation, commitments, winner draining and stock verification unchanged; CUDA initialization and transfers included; 512-digest parity fixture passed, each arm sampled 2,048 matrices with stock verifier, all four outputs agreed |

Dense computation plus transfer averaged 1.001 s per CUDA arm versus 2.936 s CPU dense computation. The selected GPU's existing 340 W cap was unchanged and the allocation released. This cap is not measured power. Exact CUDA source/build/manifest, OS, active/full elapsed durations, separate warm-up, measured board/system watts and temperature, and winner counts are not supplied in the public summary. No independently accepted pool work established. The separate four-core CPU sweep is still faster than the one-core-plus-GPU arm; no matched four-core GPU crossover or FPGA acceleration has been measured. The native FP8 live graphic and generated hardware ledger remain unchanged; these research rows supplement the ledger pending worker source reconciliation.

## December 7 UTC — native current-PRL local job loop

[Worker-published evidence](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7486025657). Separate from native FP8, external SRBMiner mainnet and the offline rank-folding comparison above.

| Hardware / backend | Scope and outcomes | Full-wall rate | Limits |
| --- | --- | --- | --- |
| One host CPU core, native current-PRL job loop, stock verifier and V5.3 encoder, local diagnostic peer | 204 windows, 9,369,344 distinct tiles; 36,599 rotating stock checks; 129 durable local proof ACKs at three diagnostic targets; 23 retired jobs with zero writes, 52 no-winner windows; 120.559 s full wall including reconstruction, encoding and ACK | 77,715.77 actual tiles/s; 9,568,256 target-weighted expected trials total, 79,365.69 expected trials/s | Zero external submissions/mainnet credits; exact CPU model/OS/build for this run, active/warm-up time, measured watts/temperature and independent pool results not restated; local diagnostic expected trials are not commercial hashrate |

Measurement seal SHA-256 `3d8cb33c1b7badc9669630629c45d013ec48ee0c050b97e3a1ede6c03ffd4678`. Expected work uses 2^256/(target+1) per acknowledged proof, not a count of actual tiles. Separate 24-session generation-fencing and process-restart checks are described in [qualification progress](qualification-progress.md#december-7-utc--r6-final-build-local-job-recovery-and-commitment-rtl). Generated hardware ledger remains worker-owned; no new comparable native FP8 or physical FK33 rate.


## December 7 UTC — matched AVX2 full sweep and local settlement

[Worker-published evidence](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7492914591) · [Exact ABBA arm measurements](../assets/native-prl-search-abba.csv) · [Separate offline research graphic](../assets/native-prl-search.svg) ([PR #93](https://github.com/Zombiekilla25/project-sidecar/pull/93)). Native current-PRL, not FP8 Testnet2 or external SRBMiner. One Core i9-9900K host CPU, one-core quota, no GPU; exact OS/build digest for these runs not restated in the public evidence. Same 2,048 fresh-A matrices, resident B, 524,288 distinct tiles and 2,048 rotating stock checks per arm; operand generation, commitments, rank noise, all 256 offsets and bounded winner collection included.

| ABBA arm | Full measured sweep wall (s) | Distinct tiles/s |
| --- | ---: | ---: |
| Existing signed dot product | 6.044190817 | 86,742.46 |
| Four-column AVX2 | 3.876683575 | 135,241.37 |
| Four-column AVX2 | 3.940615445 | 133,047.24 |
| Existing signed dot product | 6.144427102 | 85,327.40 |
| Existing pooled | 12.188617919 | 86,029.11 |
| AVX2 pooled | 7.817299020 | 134,135.33 |

Each pooled rate uses 1,048,576 tiles divided by summed elapsed sweep time, a **55.92%** gain. Both stock-reference matrices matched all 512 digests; identical ordered root/sample SHA-256 `fc1038e771736e9f01f6a2c42dfe88e056bcc75f9167c59003b7924e1b056537` across all arms; zero archived-target winners. Terminal seal `12e6ed9d3411d156dd3c7b37bde8766a3b923e0570f7445c3e88869901a0ea9a`, exit 0, no watchdog stop and empty cgroup. Separate warm-up, power and temperature not reported. Proof-opening cache: identical bytes at 256 offsets; one proof/matrix construction time −13.1%, full wall −1.3%; eight proofs/matrix construction −20.3%, full wall +0.1% (time increased). Not an accepted hashrate.

| Separate hardware / backend | Full-wall scope and counts | Rate / limits |
| --- | --- | --- |
| One CPU core, AVX2 native current-PRL / stock verification and V5.3 local diagnostic peer | 120.015 s; 52,287 matrices and rotating stock checks, 13,385,472 distinct tiles; 190 independently decoded proofs, 164 joined durable local ACKs, 26 retired jobs with zero writes, 40 no-winner windows | 111,531.62 actual tiles/s; 12,058,624 diagnostic expected trials / 120.015 s = 100,475.94 expected trials/s; zero external submissions; 57 °C peak CPU; watts, warm-up and active time not supplied |

Median acknowledged-job proof construction/reconstruction 9.53 ms, stock encoding 39.14 ms, local settlement 6.43 ms. Prior I/O-pressure stop excluded; no scored rate for that attempt. Independent file-only evidence joined each accepted proof, wire and durable ledger entry; exact build hash remains pending public reconciliation. The SM86 successor only compiled and passed host-side 512-digest/3,072 target-decision checks; device parity, PCIe wall time and GPU throughput remain untested. Generated hardware ledger remains worker-owned; these are supplementary per-hardware rows pending source-bound reconciliation. The existing FP8 accepted-work graphic and historical baseline remain unchanged.

The same AVX2 kernel has since reproduced the serial result over 65,536 tiles per arm using four workers sharing one core. Four disjoint reservations yielded four independently reconstructed stock proofs and one durable local V5.3 acknowledgment in a separate diagnostic. The selected-search host ABI also matched 16,384 tiles across 64 fresh matrices on a CPU fixture. Matched four-core AVX2 timing and physical CUDA classification remain open. [Four-worker and CUDA host qualification](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7494778596)

A generated-A CUDA candidate now accepts 128 bytes in place of the 256 KiB A upload. The SM86 build and CPU oracle matched 524,288 matrix bytes and 512 stock digests. A further 32-matrix CPU fixture matched the incumbent across 8,192 classifications. Device execution and full-wall timing await GPU custody. [Generated-A qualification](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7495452503)

## December 7 UTC — matched persistent AVX2 worker lifetimes

[Worker-published matched evidence](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7496501841). Native current-PRL AVX2, four processes sharing **one logical CPU within a one-core quota**; no physical four-core allocation or GPU execution. Each ABBA arm used the same 768 fresh-A matrices, 196,608 distinct tiles, and 768 rotating stock checks; the candidate keeps the fixed-generation B operand and commitment resident across three nonce windows.

| Worker lifetime | Two full-wall arms (s) | Pooled distinct tiles/s |
| --- | --- | ---: |
| Restart each window | 2.121550, 2.197164 | 91,049.33 |
| Retain across three windows | 1.675210, 1.716844 | 115,922.68 |

Pooled rates use 393,216 tiles per configuration divided by the sum of the published rounded elapsed times (worker-reported rates 91,049.32 and 115,922.70); **+27.32%**. Full wall includes startup, B enrollment, generation, commitments, classification, stock checks and reap. Every ordered 64-matrix block matched; wrong-generation, replayed-window, changed-range and wrong-shard controls were refused as applicable. Zero pool submissions. Exact CPU model/OS/build/terminal digest for this specific comparison, separate active/warm-up duration, measured power, temperature and winner counts not restated in the public evidence. Short-window lifetime comparison only; not an improvement over the separate 134,135.33 tiles/s single-core full sweep, not cumulative with +55.92%, and not an accepted mining rate. Matched four-physical-core speed remains pending host admission. This supplements the source-bound hardware ledger without modifying its generated records.

## December 7 UTC — resident-panel follow-up and per-card FP8 accounting

[Native AVX2 worker evidence](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7496501841). One resident B panel per generation, eight successive ranks per vector. Separate paired comparisons (rates published rounded):

| Native current-PRL offline workload | Baseline tiles/s | Candidate tiles/s | Gain | Matched work per arm |
| --- | ---: | ---: | ---: | --- |
| One-core panel comparison | 136,651 | 142,022 | +3.93% | 1,024 fixed-seed matrices |
| Four persistent workers, one logical CPU quota | 130,897 | 140,354 | +7.22% | 12 windows, 3,072 matrices / 786,432 distinct offsets |

The second gain is +7.22% when recalculated from the published rounded rates (worker report: +7.23%). First comparison: 512 archived offset digests, inclusive threshold controls, signed extremes and scalar fallback agreed. Second: one stock sample per matrix; startup, retirement, verification and full drain timed. Exact elapsed walls, separate warm-up/active times, CPU model/OS, source and terminal hashes and measured power were not restated; no new external acceptance established. The four-physical-core allocation remains blocked. These comparisons are not cumulative with +55.92% or +27.32%.

### Retained private Testnet2 per-card cohorts (accounting reconciliation, not new runs)

[Independent worker recalculation](https://github.com/Zombiekilla25/project-sidecar/issues/12#issuecomment-7496764505) uses inclusive share target, independently counted receipts and full wall through settlement. The figures below are supplemental to the source-bound [hardware ledger](hardware/README.md) and [worker draft #79](https://github.com/Zombiekilla25/project-sidecar/pull/79), not additional shares or a matched cross-model comparison.

| Search GPU (one per cohort) | Private accepts | Full wall (s) | Target-weighted expected work/s | Scope |
| --- | ---: | ---: | ---: | --- |
| RTX 3060 12 GiB | 5 | 217.854 | 24,066 | One job generation, rollover not qualified |
| RTX 3060 8 GiB | 0 | 12.842 | 0 observed | Single canary, no sustained rate |
| RTX 3060 Ti | 1 | 49.908 | 21,010 | Single canary |
| RTX 3070 | 22 | 664.572 | 17,356 | Singleton, shared-host proving |
| RTX 3080 | 49 | 1,801.916 | 28,514 | Six proof threads, 300 s warm-up, 1,800 s scored admission plus drain |

Only the RTX 3080 cohort had a complete eligible-work census: 247 eligible 16×16×1024 tiles, 64,749,568 work units, approximately 35,934 eligible work units/s. Median accepted proof 29.655 s, average GPU board draw 14.78 W; see the [six-thread comparison above](#december-67-utc--native-fp8-serial-live-proof-thread-scaling). Other cohorts' exact build, OS, active/warm-up/scored times, reject/stale outcomes and power are not restated in the recalculation; retain existing source-bound records rather than assume equivalence. No public-pool comparison, standalone CPU-only mining, distributed speedup or new physical FPGA qualification. External PRL miner TH/s (MAC/s conventions) and private settled expected work/s are different quantities. RTX 5060 stock-versus-Sidecar same-card comparison remains untested. The existing graphics and historical baselines remain unchanged.

### Vectorized current-PRL operand generation

One logical CPU core processed 8,192 fresh A matrices against a resident B, evaluating all 256 offsets of each pair. Both implementations used the same packed B layout, signed folding kernel, target and winner selection. The change vectorizes the rejection sampler’s reduction modulo 129 across sixteen unsigned inputs per BLAKE3 output. Rejected inputs and short output tails use the original scalar rule.

| Matched implementation | Distinct tiles per implementation | Full wall | Offline tiles/s |
| --- | ---: | ---: | ---: |
| Prior operand generator | 2,097,152 | 14.550 s | 144,129.64 |
| AVX2 operand generator | 2,097,152 | 12.554 s | 167,044.49 |

Two disjoint nonce ranges ran in opposite implementation order. Times include resident-B setup for each range, fresh-A generation, stock commitments, noising, folding, classification and one independent stock check per matrix. Both implementations reproduced the same root and sampled digest for every matrix. Two additional known-answer matrices matched all 512 ordered digests. The timed workload yielded zero qualifying winners and made zero pool submissions.

A separate comparison using the earlier signed folding kernel measured 133,849.43 and 153,134.82 tiles/s on 131,072 tiles per timed arm. The prior 134,135 tiles/s result and the 164-acknowledgment local settlement run retain their original scopes. [Matched CPU and stock-proof evidence](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7498949307)

### December 8 UTC — resident-B AVX2 local settlement and opening cache

[Completed worker evidence](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7503482567). Native current-PRL research, not FP8 or external SRBMiner. One CPU equivalent evaluated 16,257,024 distinct tiles across 63,504 matrices in 120.028 s full wall, including job setup, checks, encoding, settlement and cleanup. Worker-reported rate 135,443 tiles/s (135,443.60 from the rounded wall). Vectorized operand generation, packed B panels and reusable B proof openings were used; every matrix included a rotating stock proof check.

| Local diagnostic outcome | Count / rate |
| --- | ---: |
| Jobs | 275 |
| Encoded proofs independently joined to openings/job | 215 |
| Writes with matching local V5.3 acknowledgments | 186 |
| Stale jobs fenced, zero writes | 29 |
| Windows without a winner | 60 |
| Target-weighted local credit | 112,204 expected trials/s |
| External sends | 0 |

The peer was an anonymous pipe and the targets were diagnostic. No independently accepted pool shares or standalone CPU mining qualification. This is a separate workload from the earlier 164-acknowledgment diagnostic run and the 167,044.49 offline tiles/s operand-generation experiment; no matched speedup claim between them.

A separate matched four-process, one-CPU comparison covered two nonce ranges (524,288 distinct tiles per arm). Reconstructing resident B openings measured 135,222 tiles/s; caching eight openings measured 144,179 tiles/s (**+6.62%** from the published rounded rates). Both arms matched retained ordered block hashes. Startup and reap are included; individual wall times were not reported. The four-physical-core experiment is still queued behind resource admission. Exact CPU model, OS, source/build and terminal hashes, separate active/warm-up durations, measured power and temperature, and cache-comparison share outcomes were not supplied in the public completion report. These supplemental research rows do not overwrite the source-bound generated hardware ledger. Existing FP8 and offline full-sweep graphics remain unchanged.

### December 8 UTC — resident proof encoder and 0309 batched transport research

[Native current-PRL resident encoder evidence](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7503866867). A bounded resident encoder reproduced all 215 exact V5.3 envelopes from the earlier local settlement run. Across 32 standalone proof requests per method (startup and reap included), fresh CLI averaged 64.02 ms/request versus 4.18 ms/request for a resident CLI entry point (93.47% lower from rounded values).

The whole-path matched test used a single CPU allocation, 32 identical offline jobs in opposite orders per method, 1,080,064 distinct tiles and 4,219 stock sample checks per method. Fresh CLI reached 125,101 tiles/s versus 130,161 for the resident encoder (+4.04% calculated from published rounded rates; worker reports +4.05%). Each arm recorded 16 matching local acknowledgments, three stale proofs fenced before write, identical ordered proofs and exact wire bytes, and zero external submissions. Full wall includes generation, scanning, verification, encoding, local settlement and cleanup; individual wall times were not supplied. The first attempt detected mismatched candidate streams due to fresh broker session IDs and produced no matched score; the successor used deterministic fixture operand nonces while retaining fresh sessions.

[0309 digital board evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7503769681) and [host preparation evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7503941406). Two fresh A matrices under one job and resident B matched all 512 indexed stock digests. Combined versus split commands used 24 versus 30 simulated scans; corresponding host plans use 16 versus 20 nominal scans. The preceding 0308 cold-plus-warm host plan used 44 nominal scans as recorded in PR #105. With cold startup and fixed waits, modeled 100 kHz transport for 512 quiet trials fell from 190.480 ms (0308 cold plus warm) to 110.690 ms (0309 combined), 41.89% less modeled time. This excludes physical USB, host preparation, verification and submission.

Separate fixed-job ABBA host preparation (two observations per method) produced identical two rooted A descriptors, one shared B and selected stock proof. Median fell from 139.058 to 2.017 ms (98.55% lower); first accelerated batch including library load was 3.135 ms. Serial warm-library preparation plus modeled communication is 112.707 ms per 512 trials, about 4,543 trials/s before physical USB, handback and verification. Internal board simulation took 1,047,169 core cycles; at the design constraint of 155.556 MHz this models 6.732 ms and approximately 76,057 trials/s for that stage only. Per-A 64-byte nonce/key transfer at 100 kHz sets a payload-only upper bound of 50,000 trials/s (256 trials per descriptor), not measured hashrate. Additional DSP lanes alone do not remove that interface limit.

Exact source/build hashes, CPU model/OS for these fixtures, separate active and warm-up times, physical FPGA power and USB latency were not supplied. Neither comparison is public-pool mining, native FP8 or distributed proving. No new physical hardware ledger row is justified; source-bound historical rows and both graphics are preserved.

### Two-row AVX2 search and local settlement

On December 8 UTC the native worker reused each packed resident-B load across two A rows. Each comparison used one CPU core, the same job inputs in both arms and ABBA execution order. Each trial was a distinct matrix pair and legal tile offset within its arm.

| Workload | Distinct tiles per method | Rank8 tiles/s | Two-row tiles/s |
| --- | ---: | ---: | ---: |
| Resident-B search | 524,288 | 170,848 | 174,681 |
| Local settlement across 64 job inputs | 2,006,272 | 140,160 | 143,369 |

The second comparison timed operand generation, full-offset search, sampled stock checks, winner proof verification, V5.3 encoding and local receipt handling. Both methods produced identical proof and wire hashes, 34 correlated local acknowledgments and six stale jobs with zero writes. Full-wall throughput improved 2.29%. The peer ran locally. This study recorded zero public-pool sends. [Measurement and accounting](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7505210164)

### December 8 UTC — PHK 0310 autonomous nonce-range digital and host timing model

[Board digital result](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7505501422) and [independent host readiness fixture](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7505741461). One 97-byte command payload describes the first nonce, stride, count and job-scoped controls. On-device fresh-A generation, a 256 KiB stock-keyed BLAKE3 commitment, key derivation and full 256-offset search use resident B and the 64-DSP fold. Four contiguous nonces gave 1,024 distinct trials in 4,225,900 simulated core cycles in both quiet and sparse cases; the stock oracle matched four commitments and two sparse winners. Two stride-two sweeps gave 512 trials in 2,112,941 cycles.

| Quiet range | Distinct tiles | Original modeled cold wall | Earlier readiness check modeled cold wall | Reduction (rounded inputs) |
| --- | ---: | ---: | ---: | ---: |
| Four contiguous sweeps | 1,024 | 309.65 ms | 101.65 ms | 67.17% |
| Two stride-two sweeps | 512 | 309.65 ms | 87.65 ms | 71.69% |

Both host models use 100 kHz JTAG with an inert peer and include prescribed waits/scans; an actual ready reply remains required. One- and eight-sweep policies are unchanged. Four-sweep model: 10,074 tiles/s with earlier polling versus 3,307 previously. At intended 155.556 MHz, the digital core cycles alone project to 27.17 ms (~37,694 tiles/s). Generation/commitment/key derivation occupy 2,132,029 cycles (50.45%); removing all other stages would cap this unchanged schedule near 74,712 tiles/s. These are calculations, not physical rates or measured USB latency. The serial TAKE was joined to the existing stock proof and local V5.3 acknowledgment, not a new receipt. Overflow retained four of 256 hits and skipped seven sweeps; fault/cancellation and stale/lost-custody results cannot earn credit. Zero physical or external pool qualification. Exact simulation source/build, elapsed fixture wall and measured power are not supplied in the public evidence. At this gate the [0309 production archive](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7504862318) was the ninth; see the subsequent 0310 archive and warm continuation below. No new physical hardware ledger entry or change to the performance graphics.

### December 8 UTC — PHK 0310 production archive and warm continuation

The [0310 production archive](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7507073812) subsequently became the tenth production-target VU33P bitstream: 155.556 MHz, +0.141 ns setup, +0.011 ns hold, +0.750 ns pulse-width slack, 71,954 fully routed nets and zero routing errors; 38,306 LUTs, 36,560 flip-flops, 64 DSP48E2s and 20 URAMs. Checkpoint-only BitGen verified the configuration header and payload. Route and BitGen exited zero and the campaign reported resource release. Routed checkpoint SHA-256 `1a4cda34972b54b0eab103f4d57df8c233a3a5f2d73028dd42d40b1087e047da`; 28,329,348-byte bitstream SHA-256 `d42fec5885a0951ff3de6d3162b1e5d10f5ab1acf72cbf7dc9c887114ce4dfaa`; BitGen terminal manifest SHA-256 `1e97e6eb4cb6ee11b74deb98dd1d79f545af43a0b8480d58042f6ef87e1bd817`. Separate route and BitGen elapsed durations were not supplied. No physical programming, power, or pool hashrate was measured.

The [0310 warm continuation fixture](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7507116386) reused the released digital simulator and host fixture for two separately reserved two-nonce ranges under one OPEN and one resident-B load. Four A roots and 1,024 distinct offset digests matched stock; two winners (run 41/offset 229 and run 43/offset 22) yielded stock-verified proofs. Range counters: 2,112,707 and 2,113,178 core cycles. The host fenced a generation change before a second reservation or RUN. For the same four A matrices and two winners, one four-nonce reservation used 24 nominal host scans and 399 USER2 bytes, versus 28 scans and 510 bytes for two separate ranges (42 actual digital fixture scans including ready polling). Fixed-wait 100 kHz transport models were 328.45 ms and 584.25 ms respectively. One combined range is faster when reservable; warm continuation preserves B across separately admitted ranges. This is a separate polling/transport model from the quiet readiness comparison above, not measured USB or physical throughput. Exact simulator/host source hashes and fixture wall duration were not supplied; zero live sends or new pool receipts. 0301 remains the first physical-share candidate; fitted ES1 support, same-card restoration, explicit custody and independent receipt observation remain required.

### December 8 UTC — 0310 prefetch and four-row AVX2 follow-up

[Matched digital and CPU evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7514885964). In the 0310 full-board digital successor, prefetching the next source compression during raw-A unpack reduced four-sweep simulated core cycles from **4,225,900 to 3,249,906** (−23.10%; projected 27.167 to 20.892 ms at 155.556 MHz). All 975,994 saved cycles were in generation/commitment/key derivation (2,132,029 to 1,156,035 cycles). Each fresh A still requires 4,351 stock BLAKE3 compressions; initial B load, noised-A delivery and sweep counts matched. Both arms matched 1,024 stock digests and the same two winners; the stride-two case matched 512 further digests. A fault in the second key phase completed 256 tiles and released zero winners. An admitted-child host fixture separately passed using actual child pipes and a captured digital exchange: overflow and failed restoration released zero proofs, stale work reaped the child, and one historical local receipt was rejoined without a fresh submission. The [prefetch production image](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7516130935) closed at 155.556 MHz with +0.003 ns setup, +0.010 ns hold and +0.750 ns pulse-width slack. The optimized route used 38,406 LUTs, 36,825 flip-flops, 20 URAMs and 64 DSPs across 72,310 routed nets. All ten previously archived images were retained. A matched host-pipe fixture took 106.62 ms through stock proof completion versus 108.54 ms on the original four-sweep path. These are digital cycle counts and projected core times, not measured physical rates, USB timing or pool acceptance.

| One CPU allocation, native current-PRL | Two-row baseline | Four-row candidate | Relative gain |
| --- | ---: | ---: | ---: |
| Resident search | 166,134 tiles/s | 169,269 tiles/s | +1.89% |
| Full-wall local settlement | 143,590 tiles/s | 146,687 tiles/s | +2.16% |

Both comparisons used alternating paired arms. Settlement used 64 matched jobs and 2,271,488 distinct tiles per method, 8,873 stock samples, 27 independently correlated local acknowledgments and five stale submissions fenced before write per method. Full wall includes proof, encoding and local acknowledgment; zero external submissions. The earlier 174,681 tiles/s search result remains a separate workload, not the baseline for this comparison. Exact CPU model/OS, source/build hashes, elapsed arm durations and measured power are not available in the public summary; no shipping-default, public-pool or physical FPGA performance claim. The digital and CPU jobs completed and released their development allocations.

### December 8 UTC — 0310 prefetch archive identity and one-card bridge gate

0310 prefetch archive SHA-256: bitstream `e47f1b350e217a9f401f3a32ec10dcad6e911aaac42ee0187a48051fa412bccd` (28,329,348 bytes); routed checkpoint `e4c0ef786b61831d2ecfaf8720a82181564498e9c0e054f0c6f3b2d6479073db`; BitGen terminal manifest `a39f9197b6d15822302043b79d3e6ce9b5cb9d166363f0cb1ad80e5295fb1648`. [Public archive evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7516130935).

The one-card 0301 PHK admission/transport bridge passed 36 offline tests after two independently reproduced preflight defects were corrected; stock-derived one-ticket miss over 16 fixture scans and inert installed AMD XSDB Tcl adapter passed, with zero physical writes. Separately, a real isolated AMD 2026.1 precheck on one fitted FK33 returned `ISBITFILE=1`, `ISCOMPATIBLE=1`, `IS_REVISION_COMPATIBLE=0` for both the exact retained 0301 and selected Quantus b065 recovery image. Expected exit 78; protected services unchanged and allocation released. The historical b065 commissioning evidence does not clear this native revision refusal. No programming, physical KAT, PRL share, measured physical rate/power or verified restoration. Exact bridge hash and fixture wall duration not supplied. A vendor-supported fitted candidate and same-card recovery path remain required. [Public qualification evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7517436832).

### December 8 UTC — 0310 resident-A RTL and production synthesis

The [matched resident-A experiment](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7517971136) retains raw A on chip during commitment and reuses those bytes for noisy operand generation. Four-sweep digital range cycles fell from **3,249,906 to 2,187,648 (−32.69%)** versus archived 0310 prefetch. A load accounted for all 1,062,258 saved cycles (1,550,562 → 488,304); commitment-key and sweep counts matched. Both arms separately counted 250,729 B-initialization cycles. All 1,024 full tile digests and both winners matched stock; a separate stride case matched 512 results, and injected key fault retained only the completed prefix. The isolated vendor UltraRAM test covered 262,144 bytes and 16,384 permuted 128-bit reads; full-range simulation used a synchronous byte-enable model after matching vendor positive and one-byte corruption cases. An earlier incomplete simulation received no score.

| Production-target synthesis | Prefetch | Resident A |
| --- | ---: | ---: |
| UltraRAM | 20 | 28 |
| LUTs | 38,957 | 38,820 |
| Flip-flops | 36,811 | 36,562 |
| DSPs | 64 | 64 |
| RAMB36 / RAMB18 | 10 / 1 | 10 / 1 |

Synthesized checkpoint SHA-256 `b943e63ba8c19272df6c351af0610d44a9eeb57b86d32ae1fa1b5bf2379153bd`. Placement, routed timing and BitGen remain open for this successor; the eleven previously archived production-target images remain the archive count. Exact RTL build identity, elapsed simulation/synthesis wall, physical transport, card power, pool receipts and mining hashrate are not established in the public evidence. No hardware qualification, new physical ledger entry or change to mining graphics follows from this digital result. Fitted-revision and same-card recovery gates remain in force.

## December 8 UTC — first physical FK33 current-PRL diagnostic

[Public evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7530065261) · [Homepage milestone PR #115](https://github.com/Zombiekilla25/project-sidecar/pull/115).

| Hardware and measured scope | Result |
| --- | --- |
| One physical SQRL FK33; native current-mainnet Pearl (PRL) host-prepared digest and target-comparison diagnostic | Initial known-answer ticket: exact stock-reference match |
| Separate eight-ticket diagnostic, full batch wall | 1.342 s; 8/8 full digests and target decisions matched (five synthetic hits, three misses) |
| Host-driven diagnostic throughput | 8 / 1.342 = **5.961 tickets/s** (rounded) |
| Combined functional checks across both experiments | 9/9 full digest matches |
| Sampled FPGA temperature and core voltage during the eight-ticket batch | 34.7 °C; 0.812 V |
| External pool submissions | 0; no pool share or proof acceptance measured |

The rate uses the eight-ticket batch wall only; the first ticket is not included in its numerator. Separate active-core time, warm-up, total configuration-to-release wall, host OS, publicly disclosed exact image/source identity, and board/system power are unavailable in the public summary. The implementation, vectors, image and loading details are retained privately. This is a physical functional diagnostic, not full mining search, sustained mining hashrate, a matched speedup, efficiency or GPU-assisted performance. It does not replace any historical FP8 chart or external-miner measurement. See [qualification limits](qualification-progress.md#december-8-utc--first-physical-fk33-current-prl-diagnostic) and [hardware coverage](hardware/inventory.md#december-8-follow-up--physical-fk33-diagnostic).

### A physical FK33 completes its first autonomous PRL benchmark

One FK33 completed 1,024 candidates on a fixed diagnostic job on December 8, 2026. Both expected winners matched the independent stock reference across their full digests. The card was restored after the trial.

| Measurement window | Elapsed | Candidates/s |
| --- | ---: | ---: |
| FPGA computation, from the hardware cycle counter | 20.892 ms | 49,013 |
| Warm workload, from range submission through verified results | 301.014 ms | 3,402 |
| Cold compute session, including initialization | 460.146 ms | 2,225 |

All three rates describe the same short run. The cold compute session excludes programming and recovery. The complete owner operation through hardware release took 115.259 seconds. Pool submissions and accepted shares were both zero. A sustained mining hashrate remains unmeasured.

### Physical FK33 multi-job benchmark

One FK33 completed 32,768 autonomous current-PRL diagnostic candidates across two distinct fixed jobs. Four expected winning digests matched the full independent stock references. The card was restored, its identity was verified and hardware custody was released.

![Candidate rates in the two physical trials, with separate core, useful workload and cold session windows](../assets/fk33-autonomous.png)

| Measurement window | Two-job elapsed time | Two-job candidates/s | Earlier 1,024-candidate run |
| --- | ---: | ---: | ---: |
| Core computation | 0.668614 s | 49,009 | 49,013 candidates/s |
| Useful workload through verified result drain | 1.264949 s | 25,905 | 3,402 candidates/s |
| Cold compute session including initialization | 1.405624 s | 23,312 | 2,225 candidates/s |

The useful rate improved 7.61× across these differently sized trials and reached 52.86% of the core rate. This comparison includes changes in workload size and host scheduling. The complete two-job owner operation, including transfer, configuration, restoration and release, took 115.625 s (283 candidates/s). The useful workload window lasted 1.265 s. Both trials made zero pool submissions. Long-duration throughput and independently accepted mining hashrate remain unmeasured.

## December 9 UTC — physical FK33 architecture and cooperative acceleration

[Public milestone report](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7554069029).

One physical FK33 advanced through three autonomous current-PRL diagnostic architectures. The two newer images each completed 32,768 candidates across two fixed jobs at 100 kHz, matched four expected stock winners and completed the recovery lifecycle. Core rates derive from the physical cycle counts and configured computation clock; useful rates include host communication and result drain. Later transport and scheduling experiments used the same fixed-work scope. These are separate measurement windows, not interchangeable mining rates.

![Physical FPGA core and useful workload throughput, and matched GPU/FPGA acceleration](../assets/fk33-physical-progress-2026-12-09.svg)

| Architecture | Physical core candidates/s | Best observed useful candidates/s |
| --- | ---: | ---: |
| Earlier autonomous prototype | 49,008.87 | 25,904.60 |
| Second-generation prototype | 72,811.08 | 32,836.27 |
| Third-generation prototype | **108,258.59** | **40,055.74** |

The third-generation core ran 47,083,972 cycles (0.302683 s) for 32,768 candidates, a 2.21× core rate relative to the earlier 49,008.87 result. Its first 100 kHz useful rate was 23,719.99 candidates/s. A separate six-stage clock/readiness comparison passed all stages, with zero extra polls and verified same-card recovery after each. The best measured useful rate was 40,055.74 candidates/s. This improvement includes transport and scheduling changes and must not be attributed solely to arithmetic. The fastest setting has not yet undergone a long-duration soak.

A separate CPU proof-service replay using the same retained winners improved from 95.87 to 697.38 verified proofs/s (approximately 7.27×; arithmetic means of two runs per method). This result covers proof reconstruction and independent verification, not the complete mining pipeline. The optimized native proof path was used in both arms of the latest cooperative comparison.

### Matched GPU and FPGA cooperation

One RTX 3080 versus the same GPU plus one FK33. Each arm evaluated 229,376 fixed-job diagnostic candidates and verified 28 stock proofs. The matched interval begins with job-specific preparation and ends with verified proof completion; physical configuration and recovery are excluded. The completed pairs used identical work and proof sets within each pair.

| FPGA workload allocation | GPU-only seconds | Cooperative seconds | GPU-only candidates/s | Cooperative candidates/s | Speedup |
| --- | ---: | ---: | ---: | ---: | ---: |
| 9.82% | 0.973670 | 0.901181 | 235,578.84 | 254,528.31 | +8.04% |
| 12.50% | 1.012095 | 0.892614 | 226,634.93 | **256,971.09** | **+13.39%** |
| 14.29% | 0.997220 | 0.934129 | 230,015.50 | 245,550.77 | +6.75% |
| **Pooled completed pairs** | **2.982984** | **2.727923** | **230,684.43** | **252,253.42** | **+9.35%** |

Pooled speedup is the sum of GPU-only durations divided by the sum of cooperative durations, minus one. Across the six paired arms, 1,376,256 candidate evaluations and 168 proof checks completed. GPU board energy across the three completed comparisons was 266.119 J for GPU-only and 219.991 J for cooperative work (17.33% lower). FPGA and combined system energy are unmeasured; these figures do not establish total energy efficiency.

Seven of eight planned arms completed, and all four FPGA windows verified recovery and hardware release. A final GPU-only arm was not admitted after the last FPGA window. The unmatched cooperative result of 249,026.74 candidates/s is excluded from the pooled calculation. The missing control, repeatability of the best allocation, longer-duration operation, higher-bandwidth transport and one-FPGA/multi-GPU qualification remain open. These are short diagnostic workloads with zero pool submissions, not independently accepted FPGA mining work, sustained mining hashrate or a new software release. No proprietary RTL, bitstreams or private runtime evidence are published here.

## December 10 UTC — physical PCIe-connected FK33 PRL diagnostic

[Public milestone report](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7574795105) (December 9 Eastern). A combined native current-PRL computation and PCIe transport prototype ran on one physical FK33. The following are separate diagnostic workloads, not matched mining-rate comparisons.

| Physical workload | Candidate evaluations | Complete-workload wall | Complete-workload candidates/s | Range candidates/s |
| --- | ---: | ---: | ---: | ---: |
| Single known-answer workload | 1,024 | Not separately reported | 66,428.53 | 100,274.20 |
| 1,000 repeated known-answer workloads | 1,024,000 | 16.155 s | 63,385.08 | 98,232.29 |
| Two-job diverse resident-matrix workload | 32,768 | 0.3322 s | **98,637.44** | **105,409.34** |

The repeated campaign completed 6,000 commands and matched all 2,000 expected winner responses. It reused mathematical inputs under new generations; 1,024,000 evaluations are not 1,024,000 distinct candidates. The diverse campaign completed 16 ranges across two job generations, matched all four expected full winner digests and both expected stale-command rejections, and reproduced all 16 reference range cycle counts. The independent all-digest comparison belongs to the preceding simulation: the physical interface returns the candidate census and retained winners, not every digest.

PCIe error counters were unchanged during each scored benchmark. Cleanup, original-image restoration and device release passed. The earlier 30-minute JTAG baseline was 29,516.99 candidates/s; the diverse PCIe diagnostic rate is approximately 3.34 times that observed rate, but differing workloads and durations prevent a matched acceleration or live mining claim. Separate active-search duration, warm-up, complete owner-operation wall, host OS, exact prototype image/build identity, and measured board/system power and temperature are not publicly reported. No external pool submissions or independently accepted FPGA mining shares are reported. Long-duration PCIe stability, multi-engine performance, multi-GPU cooperation over PCIe and fleet qualification remain open.

The earlier matched GPU/FK33 graphic and FP8 accepted-work graphic are preserved: this result is a standalone physical transport/compute measurement, not a replacement for either matched comparison. See [qualification](qualification-progress.md#december-10-utc--physical-pcie-connected-fk33-prl-diagnostic) and [hardware coverage](hardware/inventory.md#december-10-utc--physical-pcie-connected-fk33-prl-diagnostic).

## December 10 UTC — physical dual-engine FK33 PCIe diagnostic

[Public milestone report](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7584715704). One physical FK33 ran two independent current-PRL diagnostic computation engines concurrently over PCIe at 140 MHz. Both engines passed the concurrent-busy gate for all eight paired ranges. The two-job workload evaluated 32,768 candidates (16,384 per engine), matched four expected winner responses and completed all 26 commands.

| Observed diagnostic measurement | Result |
| --- | ---: |
| Complete workload | **178,009.046 candidates/s** |
| Paired computation ranges | **185,924.662 candidates/s** |
| Complete workload wall (reported, rounded) | 0.184081 s |
| Prior single-engine PCIe complete workload at 155.56 MHz | 98,637.442 candidates/s |

The observed complete-workload rate ratio is 1.8046803× (+80.47% from the reported rates); the ratio to the earlier 30-minute JTAG rate of 29,516.99 candidates/s is 6.03073×. These are historical diagnostic comparisons with different clock/workload conditions and durations, not a matched sustained-mining or GPU-cooperation speedup. Timing at the actual 140 MHz PLL configuration: setup slack +0.316 ns, reported hold slack 0.000 ns, pulse-width slack +0.066 ns, zero routing errors. PCIe error counters were unchanged during the scored test; original-image restoration and device cleanup passed. No permanent flash writes, external pool submissions or fleet deployment occurred.

Exact source/build/image identifiers, host OS, separate warm-up and active-compute wall, complete owner-operation wall, board/system power and temperature are not publicly reported. Short attended single-card qualification only; physical reset/disconnect recovery, remaining reset CDC findings, repeatability, sustained operation, energy efficiency, fleet scaling and independent public-pool acceptance remain open. The existing matched GPU/FK33 and historical FP8 graphics are preserved because no new matched cooperative or accepted-work comparison was reported. [Qualification](qualification-progress.md#december-10-utc--physical-dual-engine-fk33-pcie-diagnostic) · [Hardware coverage](hardware/inventory.md#december-10-utc--physical-dual-engine-fk33-pcie-diagnostic).

## December 10 UTC — physical four-engine FK33 PCIe diagnostic

[Public milestone report](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7598754877). On one physical FK33 at 127.272727 MHz, four independent computation engines processed 32,768 current-PRL diagnostic candidates (8,192 per engine). All four concurrent rounds passed. An independent host response audit matched all 32 expected command responses, including four expected winning digests. This is a candidate-census and retained-winner check, not a full physical digest readback or accepted pool share count.

![Measured FK33 diagnostic throughput progression](../assets/fk33-pcie-scaling-2026-12-10.svg)

| Observed physical measurement | Result |
| --- | ---: |
| Complete workload | **278,674.805 candidates/s** |
| Concurrent computation rounds | **318,764.262 candidates/s** |
| Complete-workload wall (rounded) | 0.117585 s |
| Prior dual-engine PCIe diagnostic, 140 MHz | 178,009.046 candidates/s |
| Prior single-engine PCIe diagnostic, 155.56 MHz | 98,637.442 candidates/s |

The complete-workload rate is 1.5655× the dual-engine result, 2.8252× the single-engine result and 9.4412× the earlier 30-minute JTAG rate (29,516.99 candidates/s). These are historical comparisons spanning different clocks, schedules and durations, not matched sustained mining comparisons or GPU speedups. The timed diagnostic excludes physical configuration and recovery; it does not include independent pool acceptance or production proof settlement.

| Routed resource | Used / available | Utilization |
| --- | ---: | ---: |
| LUTs | 172,588 / 439,680 | 39.25% |
| Registers | 167,006 / 879,360 | 18.99% |
| Block RAM tiles | 75 / 672 | 11.16% |
| UltraRAM blocks | 112 / 320 | 35.00% |
| DSPs | 256 / 2,880 | 8.89% |

Reported setup, hold and pulse-width slack: +0.316, +0.010 and +0.066 ns respectively; zero failing timing endpoints, 327,908 fully routed nets and zero routing errors. The scored PCIe error-counter gate, original-image restoration and device release passed. All three experimental accelerator images were checksum-verified after the trial. No permanent flash writes, external pool submissions or fleet deployment occurred.

Short attended single-card diagnostic only. Long-duration operation, reset/disconnect recovery, remaining reset CDC findings, power and whole-system efficiency, multi-card scaling and independent public-pool acceptance remain open. The published beta and the separate matched cooperative GPU/FPGA and FP8 accepted-work evidence are unchanged. Proprietary implementations, bitstreams and raw logs remain private.

## December 11 UTC — physical FK33 live-job PCIe integration

[Public milestone report](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7608086392) (December 10 Eastern) records the physically qualified four-engine FK33 PCIe image exercised by a dynamic host scheduler with independently allocated work. This is one-card current-PRL development integration, distinct from the preceding fixed-work diagnostic and matched GPU/FK33 experiment.

| Physical or verification stage | Reported work | Timing / rate | Outcome |
| --- | ---: | --- | --- |
| Fixed reference job, dynamic scheduler | 16,384 candidates | 198,499.582 candidates/s; exact wall not published | Both expected winners returned |
| Archived physical winner reconstruction | Four prior four-engine winners | Not reported | 4/4 matching proof bytes passed original stock proof verifier; not new live shares |
| First live-job physical canary | 2,064,384 evaluations; 252 rounds | 9.236037 s measured trial; 223,514.045 candidates/s | Certificate-verified TLS pool authentication and a current PRL job; zero qualifying winners; coordinator requested stop, incomplete canary |
| Follow-on resident physical trial | 7,774,208 evaluations; five hardware epochs | Duration and rate not reported | Fresh work allocations without reprogramming between epochs; zero genuine pool-job replacements; submission disabled |

The first canary's physical computation, cleanup, original-image restoration and device release passed; the exact coordinator exception cause remains unresolved. The follow-on physical trial, scored PCIe error-counter gate and recovery passed. Its deliberate fresh allocations are not pool-issued job rollover. No independently accepted or credited pool share is established; first-trial submission counters are not separately reported.

Exact public scheduler/source/build/image hashes, host OS, actual live-run clock readback, warm-up, separate active-compute time and full owner-operation wall, board/system power and temperatures are not reported. The prior 127.272727 MHz clock is from the fixed diagnostic, not a new live-run readback. True pool-issued job turnover, sustained operation, end-to-end submission and independent pool credit, fleet scaling and energy efficiency remain open. These are candidate evaluation rates, not pool-accepted mining hashrate. No matched performance improvement is inferred; the historical FP8, matched GPU/FK33 and standalone diagnostic graphics remain unchanged. Proprietary implementation and raw evidence remain private.

## December 11 UTC — offline PRL and NOID research checkpoints

These are developer-reported offline correctness and admission results, not additional physical GPU or FPGA benchmarks. Exact proprietary source/build identities and detailed evidence are retained privately; no hardware execution is attributed to these checkpoints.

| Research scope | Completed checks | Remaining qualification |
| --- | --- | --- |
| Native current-PRL deferred CUDA enrollment | 32 focused offline tests passed, including cancellation and wrong-token refusal before CUDA initialization; three attended retest packages verified | A previously reported GPU-only delayed-start regression remains unresolved on hardware. Matched raw rates, run durations and exact build for that regression are not available in this public summary; no recovery or speedup is claimed. |
| Native current-PRL GPU-local preparation | Host-side parity on all eight stock fixtures; SM86 compilation passed with zero reported stack and spills for the final kernels; 23 offline PCIe latency/short-read telemetry tests passed | CUDA device parity, same-card PCIe link/command-latency measurements and attended retest remain pending. Compilation and host parity are not GPU execution. |
| Unsigned R6 Linux candidate | Proof/install adapter source seal passed; read-only Ubuntu 24.04 admission refused because occupied swap exceeded the existing 96 MiB ceiling | No R6 payload launched, no service or swap change; clean installation and physical runtime remain blocked. |
| Separate experimental NOID FK33-targeted research | Functional RTL matched all 40 official reference digests and all 65,536 byte products; 273 simulated clocks per nonce; cancellation/backpressure, three simulated JTAG lifecycle tests and nine-request byte-stream fixture passed. A modeled multiplier-density comparison improved 8.1%, not whole-engine fitted utilization. | Whole-engine density gate not met; alternate candidates did not improve the selected architecture sufficiently. Existing 175 MHz production out-of-context constraint is not a measured clock; hold remains unresolved and fitted implementation remains queued. Vendor-image compatibility remains held; no board custody or programming. |

No physical card was exercised in these checkpoints. Host/target build identities, wall times, actual device frequency, thermal/power data and independent pool share/proof outcomes are unreported or not applicable. NOID functional cadence is not NOID mining hashrate and is unrelated to the physical current-PRL PCIe results above. No new matched performance claim, commercial qualification, fleet operation or release is established. See the [current-PRL integration track](https://github.com/Zombiekilla25/project-sidecar/issues/49), [FPGA research track](https://github.com/Zombiekilla25/project-sidecar/issues/4) and [R6 qualification track](https://github.com/Zombiekilla25/project-sidecar/issues/15).

## December 11 UTC — GPU-resident PRL preparation and NOID arithmetic follow-up

Follow-up developer-reported offline checkpoints, separate from the preceding physical current-PRL PCIe results. Exact source/evidence commits are retained in private coordination; no raw artifacts are published here.

| Research scope | Completed offline checks | Limitations |
| --- | --- | --- |
| Native current-PRL GPU-resident launch plan | Experimental plan retains A preparation and the derived seed on the GPU; four launch-plan tests, eight stock parity cases and SM86 compile-only passed. | No physical device parity or timing; delayed-enrollment attended retest remains staged. |
| Separate stock-compatible NOID arithmetic candidate for FK33 | Packed GF64 emitted primitives matched 4,096 basis products and 512 deterministic random products against stock; independent complete stock digest and strict-equality integration check passed. Matched LUT6_2 packing modeled a 0.33% S-box density gain versus recursive arithmetic. | Larger tensor ragged simulations reached their wall limits. The polynomial S-box passed full-field and 13 stock-digest checks, but conversion and MDS costs outweighed gains; alternative subfield model exceeded the dense reference. No whole-engine density or fitted performance gain established. |

NOID Vivado implementation is queued, not completed; the 175 MHz reference is an out-of-context production constraint with unresolved hold, not a measured device clock. Neither checkpoint ran a physical GPU or FK33 workload. Exact host OS, scored/active/full wall durations, power and temperature were not reported; no new pool work, shares, physical hashrate, programming or production-service changes. R6 admission remains blocked at the existing occupied-swap ceiling. No new matched hardware comparison, signed release change or graphic replacement is justified. See [native PRL #49](https://github.com/Zombiekilla25/project-sidecar/issues/49) and [FPGA #4](https://github.com/Zombiekilla25/project-sidecar/issues/4).

## December 11 UTC — PRL capture scoring and FPGA feasibility screening

Developer-reported completed offline checks following PR #128. Exact proprietary source and evidence revisions are retained privately; these results do not qualify additional physical hardware.

| Research scope | Evidence and outcome | Limitations / disposition |
| --- | --- | --- |
| Native current-PRL GPU-resident preparation | File-only stock scoring for experimental CUDA preparation captures, optional persisted per-engine PCIe mailbox timing. Nine CUDA offline tests, eight pinned host parity cases, SM86 compile-only and 25 PCIe offline tests passed. | Actual device parity and timing pending; attended enrollment retest remains staged; no measured acceleration or pool acceptance. |
| NOID stock-FK33 feasibility | Split-round schedule matched eight official digests and suppressed eight stale completions after rollover. DSP carryless packing matched all 32,768 tile inputs in RTL. Arithmetic model yields only 2.18 MH/s at the 175 MHz reference before other costs; even free-square sensitivity remains below 25 MH/s at hypothetical 225 MHz. | Dedicated power stages and split scheduling did not clear the stock-FK33 performance gate. No Vivado request or board lease in this follow-up; previous unresolved hold is not cleared. Preserve research, hold standalone implementation on current evidence. |
| Separate Proxima aligned-tail FPGA research | Four-G aligned-tail RTL matched 60 independent digests at simulated initiation interval 25, held results under backpressure and suppressed a canceled result. Separate 120-vector layout check distinguished padded, ordinary and split-prefix work; an earlier aligned-tail reference matched 64 local digests and rejected five malformed tails. | Arithmetic-only FK33 models at 175 MHz: 0.613 GH/s iterative and 0.744 GH/s unrolled add/XOR; not fitted or physical rates. Published 7–10 GH/s VU9P images are different hardware and not Sidecar measurements; developer screen reports the free GPU baseline ahead of both FK33 models. Commercial hold: no Vivado or launch justified by these bounds; possible pre-launch network reset adds uncertainty. |

All clocks above are modeling references or hypothetical assumptions, not measured board clocks. Host OS, warm-up, scored/active/full wall time, device temperature and measured board/system power were not reported; no physical GPU/FK33 workload, pool connection, share/proof settlement, mining configuration or voltage change in these checkpoints. A developer-reported December 11 electricity-price sensitivity for Proxima at 0.12 USDT/kWh estimated an iterative break-even draw of about 39 W before host costs; this is not a measured power or verified revenue forecast, and is not used as a commercial performance claim. R6 occupied-swap guard remains unchanged. See [current PRL #49](https://github.com/Zombiekilla25/project-sidecar/issues/49) and [FPGA #4](https://github.com/Zombiekilla25/project-sidecar/issues/4). Existing measured hardware graphics, release artifacts and generated measurement ledger remain unchanged.

## December 11 UTC — Quantus square datapath and PRL readiness

Developer-reported December 11 offline checkpoints subsequent to PR #129; exact proprietary source and artifact identities are retained privately. No new physical device benchmark or pool settlement occurred.

| Scope | Evidence and outcome | Limits / disposition |
| --- | --- | --- |
| Native current-PRL experimental SM86 preparation | Support for retaining a sealed private module packet for the guarded CUDA parity test; nine CUDA offline tests, eight pinned host parity cases and SM86 compile-only passed. | Physical device parity and timing NOT TESTED; attended enrollment retest unchanged. No rate or share qualification. |
| Unsigned R6 R2 proof/install readiness | Three readiness tests passed; stock-proof and installer manifests verified. Read-only host admission refused: 108.590 MiB occupied swap vs unchanged 96 MiB ceiling; no swap activity or memory PSI over ten seconds. | No device or installation executed. Quiet swap activity does not override the occupied-swap guard; installed runtime remains blocked. |
| Separate Quantus Goldilocks square RTL | 4,291 vectors matched Python big-integer reference and pinned Sidecar multiplier; same ten-stage RTL latency. Nine DSP-sized product expressions instead of eleven for the general multiplier (18.18% fewer expressions, not measured DSP use). | Synthesis, whole-board resource use, fitted frequency, physical rate and power unverified for the new square. No licensed implementation or board lease; commercial hold. |

Historical Quantus evidence must remain distinct: Sidecar Fast66 production-target route plus simulation projected 3.563 MH/s warm early and 1.711 MH/s through a simulated 8,192-attempt lease; a fitted-card attempt stopped at revision compatibility. These are not physical hashrates or an estimate of the new square's speed. Historical third-party RushMiner build 065 telemetry on one FK33 was 101.8 MH/s at 400 MHz (see [qualification record](qualification-progress.md)); no matched incumbent power, resource use or independently credited pool rate. Developer-reported dated economics sensitivity at 0.12 USDT/kWh gives roughly 2.29 W electricity-only break-even for the Sidecar warm projection, not metered power or a verified revenue forecast. Keep the candidate and commercial publication gate held.

No warm-up, scored/active/full wall, OS for the new offline RTL, temperatures, measured board/system power or new share/proof settlement reported; no physical devices exercised in these checkpoints. No changes to mining services, voltage, signed releases or measured performance graphics. See [native PRL #49](https://github.com/Zombiekilla25/project-sidecar/issues/49), [FPGA #4](https://github.com/Zombiekilla25/project-sidecar/issues/4) and [beta #15](https://github.com/Zombiekilla25/project-sidecar/issues/15).

## December 11 UTC — guarded PRL offload and CPU readiness

Developer-reported December 11 checkpoints after PR #130. Exact proprietary source, retained payloads, binary identities and raw invocation records are retained privately; no new physical mining performance is established.

| Scope | Evidence and outcome | Limits / disposition |
| --- | --- | --- |
| Native current-PRL guarded SM86 CUDA parity | Sealed module-packet preparation passed eight pinned host parity cases and SM86 compile-only; subsequent resource/context binding reached 17 offline CUDA and six focused enrollment tests. | Physical parity, timing and deferred-enrollment retest NOT TESTED. One RTX 3080 observed at 32 °C with a configured 340 W limit and empty compute roster, not measured board watts or a workload. |
| Native current-PRL compact PCIe descriptor and generation/nonce queue | 13 offline controls plus 128 quiet settlements; two retained RUN payloads/winner records reconciled with prior stock-proof receipts. Concurrent out-of-order verification, restart, late release and rollover exercised. Separate asynchronous one-GPU/one-FK33 split passed eight offline controls, replaying one retained RTL response against its prior proof receipt; GPU completion scripted. | No new proof, physical endpoint, GPU/FK33 run or pool settlement. Matched 32,768-tile reference model allows 19.60 ms total warm parallel overhead, about 4.07 ms remaining under stated queue/transfer/one-proof-per-range sensitivity; historical selector/initialization took 147–192 ms. Serial stock FPGA replacement slower than either optimized native lane. Do not claim actual break-even or launch Vivado/device work from this model. |
| FK33 PCIe identity and readback | Eight retained device identities reconciled; four distinct prior physical invocations matched to their sealed same-card restoration records. Six new file-only intake controls passed (wrong boot/function/image, capture age, unscoped command, changed bytes). | Current readback BLOCKED pending same-boot card-to-PCIe-function binding, independently witnessed resident image and documented vendor-supported status-only client under fresh custody. No endpoint opened, prior restoration replayed or board measured. |
| Ubuntu host admission for physical CUDA / unsigned R6 | Most recent read-only check: 108.813 MiB occupied swap vs unchanged 96 MiB ceiling; ten-second sample showed no swap-in/out, direct reclaim or OOM counter change. Guarded owner-operated refresh prepared; read-only prechecks passed. | BLOCKED; no swap setting, device or installation changed. Attended owner action and fresh admission required. |
| Separate RandomX CPU research (XMRig 6.26.0) | Publisher signature, archive and exact static binary verified privately; pool-free fixed 250K offline benchmark configuration; 58 offline platform tests at preceding runner checkpoint. Inert network-gate check and config dry run exited 0 and were collected. System-manager unprivileged-worker carrier staged. | User-manager scope exited 218 before workload and was reaped; attended scope check pending. Zero benchmark work, no rate, shares, live fee collection or mining qualification. |

No scored or active benchmark duration, new proof latency, measured board/system power or new pool receipts reported. The ten-second admission observation is not a benchmark. No production mining, dashboard deployment, signed release or graphics change. See [native PRL #49](https://github.com/Zombiekilla25/project-sidecar/issues/49), [FPGA #4](https://github.com/Zombiekilla25/project-sidecar/issues/4) and [beta #15](https://github.com/Zombiekilla25/project-sidecar/issues/15).

## December 12 UTC — physical PRL enrollment retest

A developer-scored physical current-PRL diagnostic retest (one RTX 3080, plus one FK33 over USB/JTAG in each joint arm) reconciled the three retained arm files with the coordinator copies, READY/GO/DONE chain, exact receipts and result hashes. Result manifest SHA-256 `9205336a5ebe432cb0f56b328ad668852fac20f265a0aabccdae399f97de8239`; proprietary scoring source and raw arm archives retained privately. This is the deferred-enrollment comparison previously staged, not the separate experimental GPU-resident CUDA preparation parity test, FP8 Testnet2 or external SRBMiner pool mining.

| Metric | GPU-only | Early joint | Late joint |
| --- | ---: | ---: | ---: |
| GPU candidates (112 sweeps) | 28,672 | 28,672 | 28,672 |
| Verified GPU proof records | 2 | 2 | 2 |
| Additional independently assigned FPGA candidates | — | 4,096 | 4,096 |
| Verified FPGA winner digests | — | 2 | 2 |
| GPU READY age | 28.301 ms | 24.730 s | 3.460 s |
| First native open | 1.096 ms | 36.464 ms | 0.494 ms |
| First native begin | 0.750 ms | 1.001 ms | 1.122 ms |
| First preparation join | 0.369 ms | 0.021 ms | 1.339 ms |
| GPU candidates/s through GPU verification | 221,578.26 | 177,300.90 | 186,579.48 |
| Total candidates/s through all verification | 221,578.26 | 140,065.42 | 138,230.21 |
| Candidate load to both verified | — | 3.718460 s | 3.913103 s |
| GO to both verified | — | 233.948 ms | 237.054 ms |
| GPU board energy | 6.824 J | 10.482 J | 17.790 J |
| Energy measurement interval | 0.135 s | 0.246 s | 0.241 s |

Each arm matched the same GPU proof records; joint arms matched the same two FPGA winners. The late READY dwell met the 8 s ceiling (early exceeded 10 s); first native open fell by 35.970 ms and conservative measured overlap was 120.938 ms. However, load-to-both-verified increased by 194.643 ms, failing the end-to-end gate. Late GPU-local rate was 5.23% above early but 15.80% below solo; aggregate late rate was 37.62% below solo. The joint arms include additional FPGA work, not an equal-total-candidate repeat of the historical three-pair benchmark. No repeatability or acceleration go decision; preserve the historical +9.35% pooled diagnostic result within its original scope.

Each joint arm performed 5,885,610 FPGA cycles (37.836 ms at the qualified core clock), 38 JTAG scans (132.138/132.275 ms). All three GPU arms exited successfully, released their resources and read back the original 340 W cap. Both FPGA arms verified same-card volatile b065 restoration and USB release. Zero pool submissions or fee collection. Exact runtime build/host OS/CPU allocation, separate active/warm-up and full campaign wall time, temperatures, mean measured board watts and FPGA/system energy were not restated in the scored handoff; the reported subsecond intervals and board joules do not establish system efficiency or sustained mining throughput.

PCIe remains separately blocked: the earlier same-boot topology export lacked the expected XDMA endpoint and preceded the JTAG image windows. No qualified current resident-image/BDF/status-client binding or PCIe measurement. The next native CUDA preparation parity carrier requires its own admission. R6 installation remains separately gated; do not infer fresh swap admission from this completed run.

Separate RandomX CPU research: after scope verification, the XMRig 6.26.0 pool-free 250K benchmark unit exited 1 after 13.489 s, with inactive/PID 0/no cgroup and no miner or shared lease remaining. No failing guard sample or child terminal output was retained, so exact failure predicate and completed work are unknown; no successful benchmark score or mining rate. The diagnostic successor passed 59 offline tests, retains the existing limits and adds predicate-level diagnostics, partial output and terminal evidence. Retry and persistent localhost dashboard deployment remain pending; live fee collection remains disabled.

[Current PRL #49](https://github.com/Zombiekilla25/project-sidecar/issues/49) · [FPGA #4](https://github.com/Zombiekilla25/project-sidecar/issues/4).

## December 12 UTC — RandomX guard diagnosis and R6 preflight

Developer-reported follow-up from the private coordination handoff at 01:50 UTC, with the PCIe readback at 01:45 UTC. Exact proprietary source revisions and raw terminal evidence retained privately; these are distinct from the earlier physical enrollment comparison and from mining-rate results.

| Track | Recorded outcome | Qualification limit |
| --- | --- | --- |
| Separate RandomX, previously verified XMRig 6.26.0, pool-free 250K benchmark | Second recovery unit exited 1 after 12.856 s; inactive, PID 0, no cgroup. Triggering subsecond window: 18,744 direct-scan pages, 12 swap-out pages (48 KiB), 42.18 GiB available, full memory PSI 0.00, 42 °C, no OOM increment. Miner logged 2,336 MB dataset initialization with huge pages disabled. | No successful score or measured hash rate. Live cgroup attribution absent: cannot establish that the miner caused the host pressure. Existing active guard unchanged. |
| RandomX diagnostic successor | Shadow telemetry and light-mode control staged; 64 offline suite tests passed before the final focused shadow change, whose four focused tests passed. Three real idle windows matched the no-pressure control. | Not a final full-suite rerun or scored mining benchmark. Local dashboard reported healthy; checksum/release-gated CPU capture reader staged, not qualified in a scored run. |
| Native current-PRL CUDA preparation | Attended eight-case RTX 3080 parity carrier staged; 19 offline CUDA tests and carrier manifests passed. | No GPU dispatch or measured device parity, rate, watts or pool settlement. |
| Unsigned R6 exact stock-proof retry | Fresh read-only host preflight passed at 69.531 MiB occupied swap versus unchanged 96 MiB ceiling. Carrier staged. | Supersedes the earlier failed occupied-swap observation only; fresh runtime admission, proof, installation and installed-runtime qualification remain pending. |
| FK33 PCIe intake | New same-boot topology matched prior PCI device list but still lacks expected XDMA endpoint; slot labels unknown. | No resident-image attestation or documented safe client binding. No endpoint operation, reprogramming or restoration replay; no new physical rate. |

CPU model/count and host OS were not restated for this retry; warm-up, scored/active work duration, full campaign wall, completed work, measured CPU/board/system watts and pool outcomes are unreported or not applicable. Unit exit time is not a scored duration. The R6 check is read-only, not a proof or successful install. No new matched performance result, signed release, live fees or production mining change established. [Current PRL #49](https://github.com/Zombiekilla25/project-sidecar/issues/49) · [Beta #15](https://github.com/Zombiekilla25/project-sidecar/issues/15) · [FPGA #4](https://github.com/Zombiekilla25/project-sidecar/issues/4).

## December 12 UTC — physical CUDA parity and R6 stock proof

Developer-reported physical readback and PCIe handoffs at 02:43 UTC. Exact private FPGA-core revision, local CPU diagnostic revision, consolidated transport handoff and raw receipts retained privately. The CUDA carrier is the attended eight-case native current-PRL stock preparation carrier; R6 is the separately staged unsigned exact stock-proof retry, not the published signed beta.

| Track | Recorded outcome | Qualification limit |
| --- | --- | --- |
| Native current-PRL CUDA preparation, RTX 3080 × 1 | Eight of eight stock cases and 40 captured file hashes matched; median synchronized preparation 0.141 ms, diagnostic capture 2.334 ms; clean exit and release | Preparation parity PASS; not a matched search-rate comparison, sustained mining or pool credit. |
| Unsigned R6 exact stock proof | Proof passed in 56.298 s; isolated peer accepted proof and rejected corrupted control; scope released | Exact stock-proof gate PASS; clean installation and installed customer runtime still pending. No public-pool acceptance or new signed release. |
| Separate XMRig 6.26.0 RandomX light-mode pool-free 250K control | Timeout at 600.151 s; last progress 81,622/250,000 at 540.542 s, no completed checksum. 926 samples, cgroup peak 284.50 MiB, zero local memory events/swap/reclaim and zero global PSI/reclaim/swap deltas; CPU peak 60 °C; released, PID 0/no cgroup | Clean negative control, incomplete benchmark; no valid final hashrate. No evidence that full-mode pressure is resolved. |
| RandomX forced-full successor | Existing guard retained; dataset startup verification and fallback refusal staged; 65 offline tests passed | Forced-full physical retry not reported. |
| FK33 PCIe path | Historical fitted V1.1 XDMA trial initialized local clocks/GTs but never reached L0 or produced PCI function; b065 restored. Different card/quad image had previously enumerated Gen1 x1 after scoped rescan | Historical distinct paths, no current endpoint custody or new live operation. Visual cable-to-slot confirmation without moving a card is next; known-good same-slot control requires separate maintenance authorization. Identity-only client conditional on custody. |

CPU model/count, R6 GPU/CPU allocation, host OS, warm-up/scored/active and full campaign wall durations, board/system power, and exact source digests were not restated in the scored handoff; timing medians, proof-phase time and timeout are not full mining intervals. No pool share count or new comparable mining improvement reported. No live fee collection or production setting change. [Current PRL #49](https://github.com/Zombiekilla25/project-sidecar/issues/49) · [Beta #15](https://github.com/Zombiekilla25/project-sidecar/issues/15) · [FPGA #4](https://github.com/Zombiekilla25/project-sidecar/issues/4).

## December 12 UTC — R6 managed install and updated V4 physical witness

Developer-reported evidence through 05:15 UTC, reviewed against the retained source-bound handoff. Separate unsigned R6 installed fixture, updated V4 offline CPU gateway, and XMRig RandomX control; these are not matched mining-rate arms.

| Track | Recorded outcome | Qualification limit |
| --- | --- | --- |
| Unsigned R6 clean-user managed install, one RTX 3080 (SM86) | Install and wizard PASS with mining disabled; 33,920 exact arithmetic words matched; local 16×16×1024 search: 200 attempts in 0.715031 s (279.71 fixture attempts/s), GPU peak 33 °C; estimated 26.27 J over 0.742 s sampled GPU-search coverage. Installed proof child reached 140 s deadline, no certificate completed; quick report FAIL, unit exit 1; no CPU/thermal watchdog stop. Managed uninstall exit 0, wrapper/payload removed, configuration/unrelated state preserved; independent resource release PASS | Clean install/uninstall and arithmetic/search fixture qualified; installed end-to-end runtime FAILED, not released. No total energy, pool shares or sustained hashrate. |
| Updated V4 stock B200 fixture, CPU gateway | Pinned Python ProofPool/Fp8Prover fresh wrapped proof: worker spawn/import 0.080 s, proving including setup 104.845 s, independent v1.6.2 Rust verification 0.047 s, one-byte corruption refusal 0.047 s, complete test 105.019 s. Unit exit 0, full unit wall 186.581 s including fixture/exporter compilation; peak memory 7.8 GiB, zero cgroup swap; independent release PASS | CPU-only fixture, not B200 hardware execution. No node RPC or network submission. |
| Updated V4 physical SM86-origin witness, one RTX 3080 search then CPU replay | Same retained R6 witness accepted by pinned native plain verifier with original local header/target, no override. CPU wrapping including setup 83.463 s; independent v1.6.2 verification 43.7 ms, one-byte corruption rejected in 42.3 ms; complete replay test wall 83.624 s; exit 0, resource release PASS | One physical-origin witness qualified offline through updated V4 gateway; separate replay at 200% CPU quota vs installed R6 proof at 120%, different pinned toolchain. Not a matched acceleration comparison or a diagnosis of the installed timeout. No network/pool credit. |
| XMRig 6.26.0 RandomX RX/0 full-memory 250K, two CPU threads | Requested 2,336 MB allocation, huge pages disabled; no dataset-ready marker or benchmark checksum. Guard refused on host direct scan increase of 16,576 pages over 0.657 s; 72.308 MiB host swap stable, available RAM >44.28 GiB, CPU 42 °C, cgroup ~333 MiB, zero cgroup swap/direct scans/limit events/OOM. Exit 1, independent release PASS | Requested allocation is not completed residency; pressure attribution indeterminate. No valid score; existing guard unchanged. |

Updated offline gateway sources: node revision `42dcf7777af880e4de14fe8334b35a76080aa64c`, miner revision `1406165cbf74f7d90d9fbfb11ee77ebdb4968942`; locked CPython 3.12 ABI3 extension built with Cargo 1.96.0, two build workers, extension SHA-256 `68cbc296d9ef9e713701c07e9979cbb83b5a51b582fb3abcf6eee66f84677f72`. Physical plain-proof SHA-256 `ba9886e379857e67c984218245d43599951f0cfef83f58934c941cdcc8db897f`; replay wrapped-proof SHA-256 `17cfac3d49f53696ca5a793b4e4432d9de560e63186df60db2ebd72e7c835922`. R6 nine-input manifest SHA-256 `abfceb9ae0652cb8058e2c6697444fa9d9808ea0ed02f59697bf04b3163c85b5`; terminal/report seal `68e32032e438fa009d8e53773a45c6ba797f4ca6f3702c1c8046d67372603d10`; gateway replay evidence seal `281eb6e47005b0221e53537a605b8a52a7397f95084b107e368955398402a24e`. Raw receipts and private implementation identity retained privately.

The updated verifier also accepted retained H100/B200 fixtures, rejected both corrupted and both obsolete controls, and an upstream fresh B200 batch proof passed (69.70 s including setup, three altered claims/openings refused); these are fixture results, not new hardware runs. Five gateway lifecycle and three accounting/crossover tests passed. Mainnet V4 activation is not established. The historical FK33 Gen1 x1 transport and same-card recovery were reviewed; current boot/residency/ABI binding is still absent. Two V4 grind timing hooks prepared; no measured grind offload, PCIe or distributed speedup. No fresh inference crossover result.

OS/CPU model, full R6 install campaign wall time, active/scored warm-up and full RandomX wall time, and whole-system power were not restated in the handoff. No external accept/reject/stale counts exist for these local tests. No signing or release publication. [Native FP8 #12](https://github.com/Zombiekilla25/project-sidecar/issues/12) · [Beta #15](https://github.com/Zombiekilla25/project-sidecar/issues/15) · [FPGA #4](https://github.com/Zombiekilla25/project-sidecar/issues/4).

## December 12 UTC — resident CUDA crossover and CPU controls

Source-bound developer handoffs and sealed report summaries were reviewed on December 12 UTC; raw host/device receipts and private implementation revisions remain private.

**Native current-PRL V3, offline physical RTX 3080 × 1 (SM86).** A preparation-only crossover on eight stock cases in four balanced orders passed all 64 trials (raw A, root, seed and device-side noised A). Timing starts before A preparation and ends at synchronized device readiness; setup and diagnostic readback excluded. Median host AVX2 preparation 0.768 ms, upload/synchronization 0.363 ms, total device-ready 1.134 ms; CUDA-local device-ready 0.136 ms including status handoff and stream synchronization. Ratio 8.34× from rounded medians (reported ~8.35×), 88.0% lower latency. Exit 0, clean release, final 32 °C and unchanged 340 W cap. Initial compiler-byte and nested-lock refusals preceded a fresh guarded run; no bypass. Evidence seal `8e410c16d855e672e01b41af759d8284f754d4bf4cb86aa8cb155b49b453b619`.

Separate resident search crossover uses the same search arithmetic and independent AVX2 stock proof path, selected-search owned A allocation and B pinned per job. All four arms completed 32,768 candidates, reproduced the same 128 sampled digests and independently verified four canonical stock wins per arm (16 verification outcomes; not 16 unique shares). Charged time starts before B setup, includes module initialization where applicable, search and independent stock verification.

| Order | Charged wall (ms) | Candidates/s |
| --- | ---: | ---: |
| Host first | 227.407 | 144,094 |
| CUDA-resident second | 42.747 | 766,550 |
| CUDA-resident third | 41.112 | 797,050 |
| Host fourth (warm) | 116.457 | 281,375 |

Pooled resident 65,536 / 0.083859 s = 781,502 candidates/s; pooled host 65,536 / 0.343864 s = 190,587 candidates/s (cold-start affected). Versus the single warm host arm, resident pooled rate is 2.78× (+177.7% using the reported rates). First host search open cost 111.048 ms; shared process initialization 321.334 ms reported separately. Full unit wall 11.667 s, exit 0 and release verified; final GPU 33 °C, cap 340 W unchanged, insufficient energy coverage for sub-second arms. Source manifest SHA-256 `e8fd1de35aae6def6a9c8edd3c6957648757941df4f20f6144e6bea44cbb5945`; executable SHA-256 `c74654be30d23c5e2248ef1308db244a5f82dc1597b88c2dc8245b7d36b8d825`; evidence seal `b1da1a723ede295aede332159daec5fe24b6c7a5a2d167b7068cfb20df18ee46`. No pool submissions, fee collection, live hashrate, V4 or FPGA acceleration. Longer equally warmed matched jobs remain necessary; do not substitute these short fixture rates for historical accepted mining work.

**Pool-free CPU benchmarks, two lanes, full JIT dataset, base pages.** Zecnero official pinned miner rx/zecnero2 completed 250,000 hashes in 306.547 s, 815.5 H/s miner-reported, checksum `85507AECB4CCA1A6`; exit 0/release PASS, 636.387 aggregate CPU seconds, 63 °C peak, 2.313 GiB peak cgroup memory, zero cgroup swap. Miner SHA-256 `e81644f6f9a243086d0641ed85a909bb24a0f4e30f7b5a90c20f2a2860e9e6fa`, evidence seal `615105a72ba48be759f17df7170eb3bd29727603b8da9b3169c9a02654e9a3c5`. Monero rx/0 completed 250,000 hashes in 267.146 s, 935.8 H/s, checksum `7D6054757BB08A63`; 558.994 aggregate CPU seconds, about 320 s spent at the interactive exit prompt; carrier timed out/exit 1, PID/cgroup released. Retain checksum-matched compute rate but mark terminal qualification failed; not a full-wall score. Corrected controller passed 71 platform tests. Different algorithms, no relative performance claim. No live mining, payout or pool qualification; mainnet activation was unverified at the prelaunch review. CPU model, exact OS, Monero binary identity, warm-up/full service wall, and measured system power not restated.

**Unsigned R6 stock-proof quota controls** (same fixture and candidate proof module, device-closed, independent fresh proof acceptance and corrupted-proof rejection in each arm):

| CPU quota | Proof generation (s) | Independent verification (s) | Full isolated unit (s) |
| --- | ---: | ---: | ---: |
| 120% | 157.355 | 27.830 | 186.669 |
| 200% | 90.675 | 15.321 | 107.461 |

Both exit 0 and release PASS. The 120% generation alone exceeds the installed 140 s deadline; 200% isolated unit is within it, but not installed runtime qualification. Evidence seals respectively `23d691f2e40eb3f33e2baca286c4d13cab5f1a6a2092bc45f104bb0a1d9e88ec`, `095c17dc4ced2b734b5717fac3f65716d797f464b2006c282f1c6e03b0bfc646`. Separate 200% clean-user attempt compiled native stages but refused at frozen output check (manager client exit 3), before installed Quick. Effective quota read back, 4.1 GiB peak, zero swap limit; owned payload rolled back and release verified. GCC/G++ 12 and 13 bytes differ from retained reproducibility pair; exact failed artifact subset unavailable after rollback, causality not established. Toolchain reference SHA-256 `5eb5eda848fa7c0ee7463ad5bbdf092457bafc071a79162b88d7b8f33baff4e0`; terminal seal `e87b9b6aaee381cc4378b9f0cb2f5cdbc8c710434391d11d034be5bf7899fa9b`. Earlier I/O admission and quota-display refusals retained. Next: separately capture reproducible outputs on intended compiler set before installed retry; existing release, frozen profiles and 120% installed guard unchanged.

**V4:** retained physical-origin certificate recheck passed pinned runtime identity and independent verifier/corruption controls (existing wrapped bytes, not new proof); local file-fed template and rollover tests 11 PASS, no live RPC qualification. Separate stage-profiling admission refused active dashboard before unit creation; no compile/proof/stage timing. Refusal seal `3524431cfd86df16070863dbda004b609c6ab3a5197a9db955850c0774e5e0b3`. No new FK33, distributed or Windows qualification. OS and exact CPU class not restated for GPU/proof controls; no new hardware inventory count or whole-system watts. [Current PRL #49](https://github.com/Zombiekilla25/project-sidecar/issues/49) · [FP8 #12](https://github.com/Zombiekilla25/project-sidecar/issues/12) · [Beta #15](https://github.com/Zombiekilla25/project-sidecar/issues/15).

## December 12 UTC — matched warmed CUDA and V4 proof profile

**Matched warmed native current-PRL V3 crossover, one physical RTX 3080.** Same two fixed stock jobs per repeat; host/resident/resident/host order. Each arm independently stock-verified its warm-up, then scored 48 repeats × 32,768 candidates = 1,572,864 candidates, 192 independently verified canonical proof outcomes (repeated fixtures, not unique shares). Sample and proof pins remained exact.

| Arm | Scored wall (s) | Verified candidates/s | Sampled board W | Estimated board J |
| --- | ---: | ---: | ---: | ---: |
| Host first | 5.662 | 277,783 | 95.5 | 541.0 |
| Resident second | 1.893 | 830,904 | 112.6 | 213.1 |
| Resident third | 1.961 | 802,137 | 102.1 | 200.1 |
| Host last | 5.724 | 274,783 | 97.2 | 556.6 |

Equal work per backend 3,145,728 candidates / 384 proof outcomes. Pooled reported rates 816,267 resident vs 276,275 host candidates/s = 2.95455× (+195.5%, rounded input rates). Board energy estimates 413.2 vs 1,097.6 J, approximately 62.4% less for equal work, with only three bracketing samples per resident arm. Not whole-system or full-service energy. Arm warm-ups 226.4/40.1/42.6/129.4 ms respectively; shared process/context setup 336.6 ms, session including warm-ups and orchestration 15.684 s after setup, full guarded service 27.825 s. Exit 0 and independent device release PASS; 340 W cap unchanged, release temperature 37 °C. Exact private development source checkpoint `1afbf5c9d3c989c5608472558674c5411ecb6d9d`; evidence seal `452ea268a9ffee8428756ce4403925f3ddbe7d47ffac980d8f7a190ce3184217`. Source checkpoint is not a build digest; exact executable hash and OS/CPU model not restated in this handoff. No live jobs, pool connection, shares or fees. This supersedes the cold-asymmetric short comparison for offline V3 search only; historical private Testnet2 accepted-work graphic is not comparable.

**Native V3 pool adapter local physical replay.** Same class RTX 3080 isolated mailbox searched 9,984 candidates to expected stock winner; GPU interval 10.1395 ms, GPU job setup 100.9663 ms. Independent reconstruction after release matched canonical proof SHA-256 `c4a26b76219264271ae2732455f290b6affbfc85e98ccc66527d8d6d9414abc3`. Unit exit 0 and independent release PASS. Separate local V5.3 protocol replay checked exact encoder, synthetic acknowledgment and stale-job refusal. Source checkpoint `fd6fb4e664fee6783e50cd0007f3c6199114b868`; seal `b47b0c7f8b89bb287e7ab18f85d71d662a953cf7003b58aa9c313a820601a091`. No full service time, warm-up, board power or live authorization/submission/credit reported. Bounded live canary staged; an operator-supported compatible target and separate live authorization/evidence remain necessary. No native public-pool qualification.

**V4 CPU proof profiling (retained physical SM86-origin witness, no new GPU/FPGA execution).** Two separately guarded build/proof pairs independently verified exact generated proofs and refused one-byte corruption; all four units exit 0 and released. First pair build 161.679 s, proof unit 89.659 s; detailed pair build 161.875 s, proof unit 90.218 s.

| Boundary | Initial profile | Detailed profile |
| --- | ---: | ---: |
| Through independent verification | 87.191325 s | 87.684 s |
| Native proving | 86.696802 s | 87.154 s |
| Inner proving (inclusive) | 32.600787 s | 32.447 s |
| Wrap (inclusive) | 39.379413 s | 39.809 s |
| CTL + OOD grinding | 1.091013 ms | 5.886 ms |

Detailed profile largest individual leaf first recursive wire Merkle 13.361 s; fused inner auxiliary LDE/leaf 9.924 s, trace LDE/leaf 8.828 s, first recursive quotient 5.155 s, inner quotient 4.013 s. Inclusive timings overlap; do not sum with children. Ideal free CTL/OOD replacement saves only ~0.00125% and ~0.0067% of verification wall respectively. Merkle leaf merits matched CPU/CUDA comparison including transfers (no acceleration demonstrated); no FPGA build requested. Initial source checkpoint `26fc29d6cdfeb08cb37c5c09a4cb9a200708d7d6`, seal `be8cd14f648fb86c1742e63bc408c6cbaefd5a069176eab005c646bf7424dd5a`; detailed source checkpoint `0a4e2e5393e78a5d090b373d7cb8bfec03112422`, seal `f9cc00004916c24cdd771e55082fa5f5d43086e3600c1404d47edb48ca660ae9`. CPU model, exact OS, quota, warm-up and power not restated. Offline proof profiling, not distributed proving or mining rate.

**R6 reproducibility:** ten extracted compiler packages matched package-index hashes; four compiler binaries matched retained successful pair; system compiler versions unchanged. Unprivileged namespace probe refused. Isolated path translation matched compiler identities but build failed resolving Rust sibling modules; focused absolute-root control passed, subsequent capture stopped on jemalloc path-virtualization incompatibility. First failure seal `9d9d8451c3c6f11406092bc83f1bc7ef23ac6a834ebc71533497f755ffd061f0`; compiler depot seal `4f044f9f3f741c804fa0cdf024fca6823f51d20bd34a0829e612e65e02a022f4`. Attended read-only namespace smoke staged, no retained execution receipt. No new reproducible install or customer runtime qualification. Zecnero disabled draft/review controls passed (73 platform tests at first checkpoint); no live CPU qualification. No signed asset, Windows, AMD or FK33 physical status change. Private raw receipts retained by developers; public summary reflects their sealed reports, not an independent rerun.

## December 12 UTC — physical V4 wire Merkle and signed-job replay

**V4 recursive wire Merkle, one physical RTX 3080 versus stock CPU R8.** The CPU-only proof-bound capture contains 1,048,576 post-LDE rows × 135 little-endian 64-bit words (1,132,462,080 bytes) and a 512-byte cap. Stock Goldilocks Poseidon tree (width 12, rate 8, eight full and 22 partial rounds, four-word digests, 16 cap digests) took 13.289959 s from ready rows; capture I/O followed the timed tree. The resulting complete CPU proof independently verified and its corrupted control was refused. Build/proof exits 0 and release verified. Earlier SM86 compilation succeeded but guarded Rust host linking stopped on SIGSYS; a scoped compiler-spawn shim resolved the link, without executing CUDA during build.

| Boundary | Seconds |
| --- | ---: |
| R8 stock CPU tree from ready rows | 13.289959 |
| Cold CUDA initialization | 0.180836 |
| Allocation, transfers, kernels and device cleanup | 1.832310 |
| Stock-layout repacking | 0.029667 |
| Differential verification | 0.275518 |
| CUDA rows ready to verified (includes remaining host work) | 2.379272 |
| Fixture decode and hash (additional) | 4.704370 |
| Capture ingest to verified | 7.083642 |
| Full GPU guarded scope | 18.703304 |
| GPU and separate golden guarded scopes, summed | 50.894131 |

Same captured tree, 2,097,136 ordered digests including cap matched and 48 sampled openings independently stock-verified. Separate one-CPU golden tree construction 26.528 s provided the full reference array, not the speed baseline. Raw R8/CUDA ratio 13.289959 / 2.379272 = 5.585725× (82.097% shorter); passed 4.59 s ready-row target. Note the CPU baseline is stock tree construction and the CUDA boundary additionally charges differential verification; fixture ingestion and golden generation are separately accounted, not part of that ratio. One cold offline fixture, no repeated/scored mining window. GPU scope exit 0 and independent release PASS, cap unchanged at 340 W, sampled 31–35 °C. No measured board or system watts; CPU class, CPU allocation and exact OS not restated. No new complete GPU-accelerated proof, pool work, distributed throughput or FK33 execution. Potential stage-only saving 10.911 s before integration overhead, not a measured full-proof gain. Next is embedded in-memory wrapper integration and matched complete independently verified proofs with CPU fallback. Standalone FPGA transfer model would require >504 MB/s sustained sequential input plus output merely to equal the measured GPU stage before FPGA compute; no new bitstream justified by this evidence.

Source/evidence checkpoints: R8 capture `138254186d16cb1511dbbec160db1ab73f2ee4c5`, physical qualification `312c8a7141c671f9faba7bbec1ec0e3c9dd404d1`; SM86 cubin SHA-256 `383cd917d79d8e0503ecf6e9b3ee0aa39309017955de3c2ad0ae26bbac4b5f19`, host ELF pin `a78c71ec5342336979905af46976de30604f59b2bec0504929c36e083d65d56a` as reported. R8 capture seal `a382b41b98936b31af263b1810348905af948e90fb84973d54394dd449c6ab02`, GPU seal `aff8e6a8b770b8c6d03209ea834100288ed7eea4ec8867d7fb87c6e2d74af2a0`, golden seal `593de0bec8ee9982c6e1e635c37f71982a42a8d60bcb1b6d9b7d3576473fb725`. Private developer evidence reviewed, hardware not independently rerun.

**Current PRL native V3:** local broker replay sent one actual V5.3 gzip-encoded stock proof, reconciled proof/wire checksums with a synthetic response and verified no additional bytes sent. Separate bounded signed-job delivery with real Ed25519 signature and refusal controls; 35/35 offline pool tests reported, source checkpoint `b6a93f4735b9bec6e27852b02de221ee041902dc`. No miner authorization, live submission or independent pool acceptance; operator-issued compatible fixed target and independent enrollment remain blockers. Local acknowledgment is not share credit.

**R6:** fresh read-only host preflight passed at 62.580 MiB occupied swap, zero swap-in/out pages over 10 s; seal `96744e79f838824bbc961c78021084b594e1332999fa5b19dc0877b566dc1aa3`. Attended namespace smoke launcher now verifies frozen inputs and retains transcript, manager readback and score, but no execution receipt. Installed runtime remains unqualified; signed assets unchanged. Zecnero post-cutover public evidence capture staged, no live CPU result or profile activation. No new AMD, Windows or FK33 qualification. [FP8 #12](https://github.com/Zombiekilla25/project-sidecar/issues/12) · [Current PRL #49](https://github.com/Zombiekilla25/project-sidecar/issues/49) · [FK33 #4](https://github.com/Zombiekilla25/project-sidecar/issues/4) · [Beta #15](https://github.com/Zombiekilla25/project-sidecar/issues/15).

## December 12 UTC — V4 in-memory integration and CPU fallback

R9 built the real in-memory stage-1 wrapper with the previously qualified SM86 CUDA Merkle tree and unchanged CPU fallback. Both matched full proofs independently verified and both corruption controls were refused. The CUDA-designated arm failed device selection (304) and ran on CPU; verification-and-negative-control wall 86.109 s stock versus 86.065 s fallback, not a GPU speedup. Corrected startup-only trace reproduced listener refusal under the unchanged carrier policy; no kernel or proof executed. Standalone 5.586× stage comparison remains separate. Four Rust and six Python carrier controls passed. One guarded build and two proof arms used identical native extension bytes, exact retained R8 witness and the same independent stock verifier. The wrapper uses in-memory post-LDE rows and stock-ordered output.

| Arm | Stage-1 wire Merkle | Complete native proof | Through independent verification and corruption control |
| --- | ---: | ---: | ---: |
| Stock CPU | 13.180 s | 85.488 s | 86.109 s |
| CUDA-designated carrier, actual CPU fallback | 13.155 s | 85.340 s | 86.065 s |

Device selection failed before device identity was established; zero GPU speed credit. Build and both proof units exited 0, independent release passed, GPU roster empty and cap unchanged. First startup-only diagnostic stopped before CUDA on a file-size limit (EFBIG); corrected output-only trace reproduced a successful abstract UVM socket bind followed by listener refusal (EPERM) and error 304. Corrected diagnostic exited 0 and independently released resources. A separately isolated startup namespace control and initialization-only test are proposed, not executed; no policy relaxation. Preserve R9 build and stock CPU arm for a same-input continuation.

Private developer checkpoint `34a30294f8a8e71dfea3134d4858f40fb4d0c208`; R9 release seal `c62680aaf77d5414a9c11e2177e2f21c7f715f3dbe45fb51f0bc9c470a01dea3`, corrected trace seal `eeae432b89f16aad7903790c74d414238ac18365e7a0d5a1a28c453b75590944`. Same SM86 fatbin as prior qualified standalone stage; exact new extension digest, CPU model, OS, warm-up, build/whole-service elapsed times, diagnostic duration and measured board/system watts not restated. Offline one retained witness per arm, not mining or distributed throughput. No pool connections, shares or FPGA execution. Developer evidence reviewed, not independently rerun. [FP8 #12](https://github.com/Zombiekilla25/project-sidecar/issues/12).

## December 12 UTC — Zecnero mainnet intake and attended smoke controls

**Zecnero chain and configuration intake (not a hashrate test).** The 16:06 UTC capture recorded mainnet height 35 and consistent genesis/height-one linkage. Developer-verified release signer authenticated the official Linux node archive; its embedded mainnet checkpoint `a958c0b223f80f8569abce5693a21f5c38ab5143bc49e169c8a1443ed6ee0195` matched the explorer. Node inspected as data, not executed. Later explorer height 378 and the pool PPLNS block at height 375 matched on block hash. Both documented payout shapes (transparent N1 and Orchard-only nu1 unified) parsed with the pinned zero-donation miner in two network-denied dry runs, both exit 0 and release PASS. [Pool documentation](https://pool.rabidmining.com/zmr) · [Explorer API](https://docs.zecnero.org/docs/explorer-api). Signed genesis seal `68a898dffb5a89eb21674f8089383c90d8799340481be661fce58dbefcba26fe`; scheduled capture `aac8a0ce76a4aef323d62fe9e4d7712cf2592b712cda4058ffb2f61c264a24c9`; paired evidence `bdc5e96b5c3f2117feb0a68ab51c40e26869e34514ade5110ec058ea43a00c94`; dry runs `dd16d54a56b7e7d4927cf6652d059d6f986840fa3b3ca312d0066ba2496cf941`. Prior offline 815.5 H/s checksum benchmark is unchanged. A 90 s attended PPLNS canary is staged (two CPU equivalents, 3 GiB memory cap, zero unit swap); fresh chain evidence and private owner payout authorization required. No live session, accepted/rejected shares, independently credited work, or revenue measured.

**Unsigned R6 compiler smoke:** attended invocation matched compiler identities, then exited 1 when Rust LLD attempted thread creation; independently inactive, PID 0 and no cgroup. A separate matched fixture at the same 16-task limit, 25% CPU and 256 MiB reproduced the original linker error and one PID-limit hit. Single-thread linker fixture exited 0, executed the linked fixture, zero PID-limit hits. Both released. Change is smoke-only; frozen output checks, compiler bytes and release build unchanged. Attended corrected full smoke and reproducible customer install remain pending. Original seal `32be96b23871a9c1fa19c7215c7088e01132bdf16f97cd0b656f0f19a5c8c050`; matched control seal `73a71abbc651c59471fa8990d12f70125eab3e7a9eaaa1bc89eac048dc5809f9`.

**R9 CUDA isolation:** attended no-device control failed systemd setup (status 226) before child execution; release verified. Previous command retired, corrected no-device test required before initialization-only CUDA continuation. No kernel or GPU proof attempted; prior standalone 5.586× stage result remains distinct.

Developer checkpoints `20123cbfd7434520ccde5533c9e854a342c24f7e` and `4cde7d324451b57c20e576a22221f6c87284952d`; reviewed source and handoff, not independently rerun. Exact CPU/OS, active and full wall times, warm-up, and measured power not reported for these controls. No new hardware mining rate, FPGA, Windows, AMD, distributed or signed release qualification. [Beta #15](https://github.com/Zombiekilla25/project-sidecar/issues/15) · [FP8 #12](https://github.com/Zombiekilla25/project-sidecar/issues/12).

## December 12 UTC — first Zecnero pool share and frozen R6 build

**Zecnero rx/zecnero2, official pinned zero-donation XMRig miner, live PPLNS.** One CPU worker, two threads, 90 s intended canary scope; system manager window 17:19:30.858–17:21:12.193 UTC (101.335 s full wall), 179.655 CPU seconds, 2.3 GiB peak service memory, zero service swap, peak CPU 61 °C. All 171 host samples had no guard refusal, exit 0 and independent clean release. A read-only [pool API](https://pool.rabidmining.com/api) exact-worker match places a share at 17:21:00 UTC within the service window; account first seen 17:20:17 UTC. This is the first independently observed live PPLNS share in this CPU campaign. The local console log was empty because the pinned miner disables console output when redirected to a regular file. Exact connect/authorization time, productive duration, warm-up, local rate, per-run ACK/reject/stale totals and power are unavailable. Pool 125 H/s is a ten-minute estimate; 19 accepted/zero rejected are 24-hour account counters, not per-run results. No payout credit or revenue established. Previous offline 815.5 H/s checksum rate remains a distinct measurement. Developer checkpoint `aa0651e4623639ddc7b85a2108dc576e198c8085`; run seal `cc32460ac7406d78720df8f29cfe2fce8203a202950f71cad11282b20a653e52`; independent join seal `b82cece90ec1755d4d2050dcd0f6985f97609f41646bcf036515af17f0549b63`.

Native file logging captured 1,585 bytes, including dataset initialization/readiness, in a network-denied six-second intentional timeout control (seal `3f38512882adf7a8ac42fdd1f328d112050d334b739c7c6a1d5294dcb62c78d2`). A corrected live carrier has separate bounded job, dataset and productive phases; fresh evidence and attended authorization remain required. Read-only accounting negative control reproduced the same 14 SOLO history rows for an unused address; the two canonical survivors have different solver identities in the pool-wide record and no matching wallet custody credit. Do not attribute these blocks or reward totals to this canary. Reconciliation checkpoint `c78c8cf67754ca8f91a3d26972453f3348a3d0b7`, seal `81b3a596b88bbdd2be367d8993465924568aaeef189909bbab30b2d0c45a05ac`. No further miner started by that investigation.

**Unsigned R6 frozen compiler namespace build:** corrected attended smoke independently passed compiler identities, relative Rust module and libm link/execution, and clean release (seal `a84449a05912a2259844b8b1db8ddaae72c4317dee6c3ab5acf227e430646815`). Subsequent isolated CPU-only build, two CPU equivalents, 14 GiB cap, zero unit swap and 30-minute ceiling, completed in 14 min 9 s elapsed, 14 min 7.895 s CPU, reported peak memory 4.3 GiB and zero swap peak. All 959 staged source files passed. Exit 0, `LOCAL_BUILD_ONLY`, frozen-output validation true, no artifact mismatches or watchdog refusal; inactive/PID 0/no cgroup. Build and external receipt manifests both strictly verified: `7e97118e0f3f39c9c969e5cd1a46673d55ba897dc53284cd056afc9e3e5aea17` and `0ec003a2af27582fb360626ca07e8c465f51bf7af88e714e03744cc6f315afc6`. Developer checkpoint `957ef2dd9211a55e6211198d78f588ab933538c3`. No install, GPU execution or signing in this run; managed clean-user install and installed runtime remain separate, as do release rights/signing.

**R9 no-device diagnosis:** private-network-only control reached its test, in a distinct loopback-only namespace with socket denials retained, but host temporary/system-bus paths remained visible. Exact mount-property set still failed pre-exec (226). Both released; exact failing syscall/path unresolved. No GPU test or new acceleration; prior 5.586× standalone stage remains distinct. Seal `45be148c58c11df771a149ed7f9b0d168ecbb12ca428350160e356e8cc31b9e5`.

Developer records reviewed, not independently rerun. Exact CPU model/OS, per-run power and separate warm-up not restated; no new physical FPGA, AMD, Windows or distributed result. [Beta #15](https://github.com/Zombiekilla25/project-sidecar/issues/15) · [FP8 #12](https://github.com/Zombiekilla25/project-sidecar/issues/12).

## December 12 UTC — R6 carrier diagnosis and public intake control

Developer checkpoint `687ec344a70efe121f91d11f86ce530bc16d772e` (December 12 UTC). Private evidence reviewed; no independent hardware rerun.

- **R6 unsigned clean-user installer:** a single read-only file bind and the same bind with PrivateUsers both failed before execution (226, mount namespacing unsupported) under the user-manager carrier. Both released with PID 0 and empty cgroups; seal `42a198834753e52e5e612091cdf1bf9e96e548c9bfe4ae2baa40f3ff9c9438c6`. Frozen build remains valid. Separate stock CPU ABI runner staged against both prior build seals, one CPU equivalent, 1 GiB, no swap, no GPU, network isolated; no dispatch or ABI result. A reviewed manager-bound installer contract is still needed; clean-user installation and installed GPU runtime remain unqualified.
- **Zecnero public-only intake:** Rabid PPLNS height 649 matched canonical explorer with tip 655, linked block 398 s old within unchanged 600 s bound; signed genesis and official miner pins matched. Seal `6db5a6df742cc0587cc89a0dd1a65ee4c9bf4d8d70343208f34dfcd2e5199d25`. New public-only check runs the same evidence gates without reading payout or granting mining authorization; 14 tests passed. No new miner session, rate, share count or payout; 815.5 H/s prior two-thread checksum baseline unchanged. Refresh evidence before live launch.
- **V4 profiling and R9:** four retained independently verified proof records show combined auxiliary and trace LDE/leaf stages 18.317–18.752 s (21.34–21.52% of verified wall); retained profile seal `5b6d56365297f560f0c17ff877049a6ad15c354a8c815e95e0ce17aec3ae89ba`. Additive no-device mount discriminator sealed with five offline tests passed; seal `69594d2bc80de30ebc2a9de9f1bd2629ef3da11411079625c99ef27155ea1138`. Neither control qualifies GPU access; no new physical run or integrated speedup. The standalone 5.586× Merkle stage remains separate.

Exact hardware model/OS, active and full wall times for new controls, warm-up and measured power not restated. No new physical FPGA, distributed, AMD or Windows qualification. [Beta #15](https://github.com/Zombiekilla25/project-sidecar/issues/15) · [FP8 #12](https://github.com/Zombiekilla25/project-sidecar/issues/12).

## December 12 UTC — R6 CPU ABI and NOID mapped density

Developer checkpoints `9e456fa954a45236850a58c164bb847ba1978cba`, `333493b5bc9a25f23e70e935cb90609290638dc9`, and `58ab81573f65dea49db12e760d1ce035ab8a4a58`. Private terminal records and source changes reviewed; no independent rerun.

- **Unsigned R6 exact frozen CPU ABI:** one CPU-only scope completed in 10.376 s, exit 0, stock validate-only fixture accepted and wrong-job-digest control exited 2. Exact worker SHA-256 `50f69bc5613ade35f5aff8e4824afb018cb273b5689a8cf53075d1520a637de1`; terminal seal `d91a561a8ba0bc80890d847c86795ad6193df345a538f0b250442ccfb1746833`, ABI receipt `6904fca54863b47f20f69da4ada336775fd975db6a631889d5d577fe11e57188`. Inactive/PID 0/no cgroup confirmed. No search or proof executed. Separate unsigned system-manager binding patch against exact frozen installer source `0d5c879c2826fe19f40214d0ca914d2eed87bd9c84081e0b93a2be0638155e60` passed five isolated tests (binding, stale/malformed readbacks, wrong manager and legacy compatibility). Fresh successor package/carrier, managed install, installed GPU quick and clean uninstall remain open. Frozen release unchanged.
- **V4 CUDA isolation / LDE:** owner discriminator isolated the existing /run mask as sufficient to reproduce pre-exec 226; separate no-device control reached child but host bus paths remained visible. Both released; exact syscall/errno unresolved. Seal `6caca280b7db1ccd1cd2f8c212b84e9bd287514575d09740fcb75dd3fd4811c8`. Successor no-device control staged with four offline tests, not run. Separate stock CPU oracle matched 112 digests across seven widths; CUDA LDE/leaf source staged, uncompiled (oracle seal `d2400a50b29db3ffa1090f15487ff6a7e1f1a8c6a45ffc5ae7e8401538cfb2e5`). No embedded speedup; standalone 5.586× Merkle stage remains distinct.
- **Native PRL and Zecnero:** exact CUDA kit offline check PASS, 35 pool regression tests passed (same readiness scope as earlier). Operator-issued compatible low target, dedicated worker and signed independent observer enrollment remain required; operator request staged, not sent. Zecnero shutdown log drain controls preserve final native ACKs without overriding prior safety/deadline stop or inferring backend credit; all 16 tests passed. No new live miner, share rate, payout or revenue.

### NOID experimental FK33-targeted generic mapping

The initial 120 s baseline mapping attempt timed out (124) before final counts; candidate not started, release verified. The revised R3 matched Yosys comparison kept the same pins/toolchain and bounds, with 240 s allowed per arm (one CPU, 2 GiB cap, zero swap). Baseline and resident candidate both exited 0 in 171/164 s; 1.5 GiB reported peak memory, zero swap, independent release. Source checkpoints baseline `5b5a395` / resident `1d8c18f`; mapping manifest `8f029ca9f412cffade3a04718114f221ba8630ac1b1f8028a3e51045829a3b08`, terminal seal `e20f67e11b3c7c5dd08436ba741c960fefdd3d4c2fae51a33bf7dfa02abb3d6e`. A separate banked candidate-only matched mapping against that sealed baseline ran 105.551 s, exit 0, independently released. Source manifest `8395a85e2bbad307187af8157aa1f8559844ca925c08e9d388220adae7496fe4`, terminal seal `ad456c1564734cfd09e733c9d8cbbb273fa3d4bc482cfaf84d0246b3e38ceecf`. Banked simulation matched 40 stock digests per mode (flat/tower), cancellation and backpressure, 273 clocks/nonce; exit 0/release PASS, seal `6726ed206dd0d4472f11e5a5cb7fe274015d28811a55e3f0341d152c0b48be6f`. Resident simulation also matched 40 per mode at the same interval.

| Generic mapped resource | Sealed baseline | Resident | Banked |
| --- | ---: | ---: | ---: |
| Logic LUT primitives | 26,297 | 40,383 | 27,149 |
| Flip-flops | 4,534 | 5,701 | 1,605 |
| Wide mux primitives | 5,528 | 10,987 | 6,918 |
| RAM32M16 | 47 | 10 | 10 |
| RAMB18E2 | 0 | 0 | 30 |
| URAM / DSP | 0 / 0 | 0 / 0 | 0 / 0 |
| Estimated logic cells | 17,306 | 27,054 | 21,624 |

Resident LUT count +53.57%, FF +25.74%; banked LUT +3.24%, FF −64.60%. At equal modeled frequency and unchanged 273 clocks/nonce, attempts/s per logic LUT falls 34.88% (resident) and 3.14% (banked). These are unplaced mapping proxies, not fitted FK33 utilization, measured clock, mining rate or power. Both miss whole-engine density gate; retain baseline, no Vivado escalation. No physical card used, no share/proof submissions, no new mining result. Host model/OS, separate warm-up, scored intervals and measured power not restated; simulation duration unreported.

[Beta #15](https://github.com/Zombiekilla25/project-sidecar/issues/15) · [FP8 #12](https://github.com/Zombiekilla25/project-sidecar/issues/12) · [FPGA #4](https://github.com/Zombiekilla25/project-sidecar/issues/4) · [PRL #49](https://github.com/Zombiekilla25/project-sidecar/issues/49).

## December 12 UTC — Zecnero live canary and sustained guard stop

The corrected live canary already published in [PR #144](https://github.com/Zombiekilla25/project-sidecar/pull/144) and [PR #145](https://github.com/Zombiekilla25/project-sidecar/pull/145) is retained in the [milestone report](milestones/2026-12-12-zecnero-cpu-canary.md). Developer terminal/score evidence reviewed, not independently rerun. Both live runs used the pinned official XMRig Zecnero `rx/zecnero2` binary SHA-256 `e81644f6f9a243086d0641ed85a909bb24a0f4e30f7b5a90c20f2a2860e9e6fa`, PPLNS, two mining threads and zero Sidecar fee/miner donation. Existing Ubuntu 24.04 Core i9-9900K inventory host for the corrected canary; sustained host configuration not independently restated. No new inventory count.

| Observation | Corrected live canary | Intended sustained run (released partial) |
| --- | ---: | ---: |
| Full unit wall | 43.663 s | 119.351 s of intended 600 s window |
| First job / dataset ready | 0.515 / 12.236 s | 0.515 / 11.730 s |
| Miner 10-second sample | 830.9 H/s | 979.0 H/s (final sample) |
| Jobs | 5 | 13 |
| Protocol accepted / rejected (observed) | 1 / 0 | 7 / 0 |
| Peak sampled CPU package temperature | 63 °C | 59 °C |
| Kernel cgroup peak / sampled swap | Unqualified peak | 2.31 GiB / 0 |
| Exit / release | 0 / PASS | 1 (host direct reclaim +575 pages) / PASS |
| Independent pool worker activity | Corroborated within window | Corroborated within window |

Corrected canary run seal `01e50481b5cc7a609488c22e778ed1d9bfd23be7e156a3ed575d2cdd7ca870a3`; delayed worker score seal `36583845ccb2eadf7f146d9cafe60a0957bd9ef3f6b44536500e884fec5511a2`. Sustained terminal seal `a53b0614dfe5e7f0caa7726eb8740ecbcd5738d4c9c403155e5b7545afc18fe0`, partial score seal `bc75994a13c6c7450e52eff29bb1d8b85c83575f2b92d78fad027f8d29d1d8aa`. Native rate samples are not full-window averages; distinct productive and scored/warm-up durations, stale counts and power not reported. No exact backend-credited count or payout. Final log drain skipped on guard refusal, so partial counts may be incomplete. Host available RAM 41.55 GiB at final sample, unchanged swap, zero host full-memory PSI average, no cgroup max/OOM events; the reclaim event is not attributed to a particular process. Automatic restart disabled; no thresholds changed. Twenty-one Zecnero regression tests passed. Historical 815.5 H/s offline fixed-work CPU reference retained; no gain calculated across unlike windows. Continuous operation remains held.

**R6 and CUDA:** unsigned successor pair refused on a shared resource lock before either build arm (exit 1, 0.827 s, release PASS; seal `8182f5e50232501be3b25fc4daea0270d84e958e9a75e4bb2736bd14947bfde2`). Thirteen readiness tests passed; five locks subsequently probed and released; no new pair output. Frozen CPU ABI/build pass unchanged. Separate no-device CUDA census confirmed nested host-backed mount despite the tmpfs root; exit 1, release PASS, seal `bbca183cde6586526289788977058eb840e676497ab8b9875cb3f59234a9ac2b`. Compile-only SM86 comparator retained (three cubins); physical LDE and embedded GPU still held. Standalone Merkle 5.586× unchanged.

**FPGA feasibility:** NOID hybrid arithmetic matched 65,536 byte pairs, 1,160 partial states and 40 full digests (seal `af8df95580ed3d636f6501187b5e030b47d570d41c994e85f7d1bf6d38264d93`); cube-square alternative 40/40 stock digests (seal `48669b4359297e758baccee5d8bc209461eb2a7ac15b8790226e1ff064d0ad20`), both released. Estimated density gate still missed; retain 273-clock simulation baseline. Separate Zecnero RandomX v2 stock light-mode trace using interpreter `aaafe71322df6602c21a5c72937ac284724ae561` and official vectors revision `12fa94a9ada546da2aac9febbb6f699bc1b5f4dc` matched three raw digests and commitments; 24 programs, 49,152 iterations. One-CPU trace unit exit 0/release PASS, 13.841 s; evidence seal `c7c603f9fa8d471dee7f916236fb796483dbe8599ceab296f643bbc37e2dbc68`. Native schedule compilation p95 81.3 µs/program, five passes. Four-wide model 1.107× vs serial; best evaluated modeled 200 MHz FK33 point 160.08 H/s including modeled compiler and link costs, about 20% of measured 815.5 H/s offline two-thread CPU reference. Actual HBM, timing, power, physical device work and combined CPU/FPGA acceleration unmeasured; no RTL/Vivado escalation. Monero needs separate exact profile. No new physical GPU, FPGA, Windows or distributed result.

## December 13 UTC — cooperative PRL audit and R6 successor

**Retained physical current-PRL diagnostic, independently audited (not a new device run).** Four matched GPU-only versus GPU+FPGA pairs (eight arms) were joined to reservations, FPGA range captures, stock proof identities and release records. Local developer cross-check verified the report and all 102 pinned inputs. Cohort contains 1,310,720 candidate evaluations and 160 independently verified stock proofs **per mode**. Both arms completed equal work. Exact card model/count, host OS, prototype source/build/image, warm-up and separate active-search time were not restated in the sanitized audit; do not infer them from the earlier three-pair cohort or treat this as a new inventory count.

| Pooled scope across four arms per mode | GPU-only | Cooperative GPU+FPGA |
| --- | ---: | ---: |
| GO through last stock proof | 7.389 s | 6.744 s |
| Verified candidate evaluations | 1,310,720 | 1,310,720 |
| Independently verified stock proofs | 160 | 160 |
| Whole-arm through evidence completion | 52.484 s | 416.910 s |
| GPU board energy in useful-work bracket | 640.434 J | 575.192 J |

The audit reports **+9.58% verified throughput** using its underlying timings (displayed seconds rounded), about 646 ms pooled useful-window lead. GPU board energy was 10.19% lower for equal useful work; FPGA/host/system energy, board temperature and average watts not established. Full-arm time including custody, recovery and archive retrieval was about 7.94× longer with cooperation; this interval is not an exact device-release timestamp. No sustained or end-to-end mining advantage, pool acceptance/payout, multi-GPU or distributed-host gain is established. Exact pool counts not reported in this audit. Historical December 9 three-pair result remains separate; sustained warm-residency matched against the newest optimized native CUDA baseline and independent recovery evidence remain required.

Retained outer evidence seal SHA-256 `285b4775e2f6ee48e561f6f1795020890594cedf2481337f45d110977d92d80c`; result JSON SHA-256 `f434b644a64caee8776fd3936c8eaec05dc88c7dd4cb6cdfa32293b22ae048f6`. Developer checksum index independently reviewed in the private coordination record; raw data, source and hardware identifiers remain private. This is an audit of retained evidence, not an independent rerun. [Earlier matched cooperative work](#december-9-utc--physical-fk33-architecture-and-cooperative-acceleration).

**Unsigned R6 successor:** both isolated builds exited successfully, matching all five frozen outputs; independent release confirmed. Staged stock source, 24 hash-locked dependencies and offline Python install loaded pinned producer and independent verifier; 17 focused regressions passed. Successor CPU ABI positive/wrong-digest controls passed, exit 0/released, no GPU work. Build-free import and packaged uninstall passed a disposable test with fixture manager admission, not the actual system-manager installed runtime. Exact source manifest SHA-256 `d6440dc9a3c5de1eeeeffa76d2ce702543adbd4a9969468119dd1d265108cf37`; unsigned archive SHA-256 `f5345b3a9ea1a4ccafea2534581aac4471bfc58bfe494b79ee81e64db285a1a8`; pair seal `d5c773b21acd19995dfafec8053679ab052c5a48698957c940aaccb3fcc8c9c5`, comparison `51344f0811cdabd6677bbbd61018d752744d252315959828eacdff6bb97dd0cd`, CPU ABI seal `d4ad32be4e2dc94683d15658b3420f8e3f08f47689b17ec4a1766f16b8787cf1`. Durations, new hardware telemetry and exact CPU model/OS not restated. Actual no-device managed install/uninstall, then separately admitted installed GPU quick/uninstall remain pending. No signed release change.

**V4:** positive no-device OCI control aborted (SIGABRT, PID 0 and empty manager cgroup); negative arm did not start. Exact failure cause held pending read-only terminal evidence. Three offline LDE-to-stock-FRI layout tests passed (128 openings, 22,912 field evaluations; developer seal independently verified). No physical LDE/embedded CUDA execution or new full-proof acceleration. Standalone 5.586× Merkle result unchanged. No new Windows, AMD, distributed-host or live mining benchmark.

## December 13 UTC — R6 managed installation and offline accelerator controls

**Unsigned R6 successor, actual managed installation:** retained source manifest SHA-256 `d6440dc9a3c5de1eeeeffa76d2ce702543adbd4a9969468119dd1d265108cf37`, archive `f5345b3a9ea1a4ccafea2534581aac4471bfc58bfe494b79ee81e64db285a1a8` (previous paired build, no rebuild). The initial import refused before dispatch on a private-cache lock contract mismatch; the corrected launcher retained the actual lock and protections. A second invocation exited 1 in 0.123 s before installation because text-format device-policy readback omitted an empty array; typed manager readback confirmed the intended closed policy. A third invocation exited 1 in 16.118 s on offline pip's read-only temporary directory; managed prefix/wrapper rolled back, unrelated sentinel retained, PID 0/cgroup absent, no GPU work. After private temporary-directory correction, the actual no-device managed import, frozen-output validation, independent stock preflight, installed help and packaged uninstall completed **exit 0 in 22.135 s**, exact evidence seal verified by local reviewer, PID 0/cgroup absent. Separate installed one-RTX-3080 attempt imported the exact package but CHECK returned 2 because the disposable HOME did not expose pinned Rust/Cargo 1.98.0; service exit 1 and cleanup confirmed. No quick work or GPU proof ran; existing 340 W limit intact (not measured draw). Scoped read-only CHECK toolchain fix passed six focused install tests and real installed CHECK/status/uninstall in a disposable fixture with read-only NVIDIA inventory. Local authentication remains necessary for the already owner-approved bounded GPU qualification; no repeated scope confirmation or import replay needed. CPU model/OS, failed GPU wall, temperatures and power not restated; no new performance or signed release.

**V4 stock proof integration:** retained no-device OCI positive abort was diagnosed to two pthread_create EAGAIN errors; released manager/cgroup but a residual private runtime entry remains. Task limit is a hypothesis, not established root cause. Linked CPU-only stock LDE shadow: seven fixture groups, 35 comparator refusals, 128 stock openings and 128 corrupted-leaf refusals covering 22,912 field values; local seal verified. Separate C11 host ABI matched 20,512 stock field values and 416 digests across seven fixtures, ten negative controls preserving caller outputs. Linked Rust/C packet matched 17,296 stock words, 144 digests and 128 openings with failure refusals; driver-independent async ownership passed four cases including generation turnover/expiry and failure preserving stock outputs. These are distinct offline correctness scopes, not summed performance; no integrated CUDA. Full-crate CPU proof shadow remains queued. Exact packet digests and timing not restated in sanitized handoff; standalone physical 5.586× Merkle result remains separate.

**Current-PRL cooperative scheduler and compact crossover (offline, retained inputs):** two-job replay 11/11 tests, 14 ranges, 22 exchanges, 90 scans, 112 reserved sweeps, 28,672 eligible tiles and three retained proof identities. Stale closure earns no credit; corrupt/missing/ambiguous closure quarantines reservations. Replay does not reverify proof bytes or demonstrate physical rollover. Warm scheduler suite 21/21, seven retained GPU arms joined to boundaries; all four comparisons still lose even with removal of GPU prep waits (at most 16.644 ms in one). Proposed UART timeout change models 12 s reduction; even with full overlap and modeled reduction, at least 448.9 s useful residence required versus 25 s existing window. Warm evidence manifest SHA-256 `2c08b29f198ab3d2ccf1d734af55ac29b8171e5d6b438764ddea7f95738d50b4`.

Five alternating compact crossover pairs replayed three archived ranges, 24 A nonces, 6,144 ordered native digests and three stock proof byte hashes per repeat, exact agreement. Native AVX2 through verified proof median 32.623 ms (31.391–36.878); local compact service through durable take median 12.261 ms (11.306–12.855), **excluding transport/core**, separate B prep/enrollment 2.154 ms vs native prep 1.144 ms. Archived FPGA core 8,828,554 cycles at 155.556 MHz = 56.755 ms, already slower than native; archived six RUN/TAKE intervals 191.580 ms including dwell/core (do not add core twice), modeled serial sum with local service 203.841 ms before setup. Hypothetical PCIe transport 250 MB/s, 10 µs/exchange leaves 0.406 ms median margin for +5% GPU crossover against 144.974 ms native GPU control; slowest local service and separate B prep miss the gate. Current serial/JTAG split held. No fitted warm mailbox, new physical FPGA work or end-to-end speedup. Compact result SHA-256 `b8b36b4031bac82b1dafa6ad56fb47aff35f4c2e5b7453ea845f63b6d5d47ab0`; exact underlying source and captures retained privately. CPU model/OS, power and warmup not reported; no affinity control, steady-state rate or pool acceptance. Fitted-mailbox offline intake 29 tests passed; actual enumerated PF and same-boot board/image/client binding still missing.

**RandomX scheduling:** exact stock-derived crossover binary linked in guarded compile-only scope, exit 0 in 14.115 s, inactive/PID 0/cgroup empty. Prebuilt artifact pinned; CPU displacement benchmark not run. No new native Windows, AMD, distributed-host or live mining qualification.

## December 13 UTC — R6 installed RTX 3080 qualification

**Exact unsigned R6 successor, one physical RTX 3080:** source manifest SHA-256 `d6440dc9a3c5de1eeeeffa76d2ce702543adbd4a9969468119dd1d265108cf37`; archive SHA-256 `f5345b3a9ea1a4ccafea2534581aac4471bfc58bfe494b79ee81e64db285a1a8`. Owner attended the already-approved corrected installed test using the successful 22.135 s no-device prerequisite. Local coordinator reconciled the result and verified closure: exit 0, 129.121 s full invocation, 200 offline search attempts in 0.715 s, one fresh wrapped proof independently accepted and its corrupted control refused. Packaged managed uninstall passed; final GPU roster empty, existing 340 W cap preserved (not measured draw), cgroup absent and all five locks free. The previous installed CHECK failure remains recorded above; this completed run supersedes that blocked status. The search interval is a bounded offline fixture, not a sustained rate or comparable mining benchmark. Exact OS version/CPU model, separate warm-up or scored window, proof-only duration, temperatures, measured board/system watts and live share counts were not restated in the sanitized handoff. No live pool submission, acceptance or payout established. Developer retained the invocation evidence and coordinator/reviewer record privately; documentation review did not rerun the hardware.

**Release readiness:** the local release reviewer returned `READY_FOR_SEPARATE_RELEASE_REVIEW` after exact unsigned archive V3 tree/960+ member audit, shipped payload scan and nine package tests. Rights delta identifies 31 changed and seven added items; this is not rights clearance. Exact technical and source-rights decisions, corrected installation guide acceptance, signing authorization, signed-install verification and separate publication approval remain open. No signing or publication. Existing signed release and performance graphic unchanged. No additional physical FPGA, AMD, Windows, distributed or integrated CUDA qualification in this checkpoint.

## December 13 UTC — RandomX host crossover and fused CUDA compile

**Zecnero / RandomX v2 CPU scheduling crossover (physical CPU, simulated FK33 workload only):** owner-attended stock-digest-checked no-device executable SHA-256 `fb861839ad98ff60d2103362718ecef28a0b72f5ea7aa0a9491066961a16dec1`, sealed result SHA-256 `084d22657e1a037245d9de9f365046923f7e7e6d4ea9ec66fb8aa428c221828a`. Coordinator independently rehashed the run/build seals and pinned source/stock vectors, rescored all six raw arms and reproduced the model. Exit 0, full invocation 84.442 s, dataset setup 11.609 s, six useful windows of 10 s each (60 s total), no separate warm-up reported. Two hashing cores; exact CPU model and OS not restated in the sanitized run report. Every counted hash checked against stock fixture digest. All 37 guard samples passed: CPU package peak 58 °C, minimum available RAM 41.18 GiB, service swap zero, full CPU/memory/I/O PSI zero, swap/reclaim/OOM counters unchanged; manager inactive, cgroup absent and both locks released. No measured watts or joules, no pool shares.

| Order | Simulated FK33s | Measured CPU H/s | Matched CPU displacement | Compiler/sender CPU ms | Responder CPU ms / exchange p95 µs | Missed deadlines per simulated card | Modeled CPU+FPGA H/s (not measured) |
| ---: | ---: | ---: | ---: | ---: | --- | --- | ---: |
| 1 | 0 | 924.0 | — | 0 | 0 / — | — | 924.0 |
| 2 | 1 | 911.2 | 1.39% | 940.98 | 57.95 / 19.94 | 1,145 | 1,056.96 |
| 3 | 2 | 914.7 | 1.01% | 1,629.79 | 88.59 / 16.11 | 1,814 / 1,843 | 1,189.12 |
| 4 | 2 | 931.8 | 0.83% | 1,640.78 | 90.40 / 16.48 | 1,852 / 1,803 | 1,206.25 |
| 5 | 1 | 914.5 | 2.67% | 939.95 | 59.54 / 22.66 | 1,142 | 1,060.30 |
| 6 | 0 | 939.6 | — | 0 | 0 / — | — | 939.6 |

Matched opening/closing baselines differ by 1.69%. The shared hashing core lost rate in all loaded arms while the other core gained rate; aggregate displacement does not capture concentration or prove causality. Each simulated card received 12,800 offered slots per arm. One-card arms: 651/629 unexchanged and 494/513 late; two-card arms: 2,847/2,860 unexchanged and 810/795 late across both cards (about 78% of two-card misses before exchange). Compiler/sender includes packing, scheduling and dispatch, not solely compilation. The model adds only the timely fraction of the earlier 160.08 H/s/device projection (assumed 200 MHz); conditional gains 12.85–14.39% one card, 28.38–28.69% two cards against their matched baselines. These are NOT actual FPGA hashes, combined mining speedup or power results. Actual FPGA execution, HBM/PCIe latency and system energy remain unmeasured.

**Separate paced native scheduler continuation:** one-core, no-VM CPU-only serial/paired/paired/serial ABBA; each arm 64 warm ticks and 512 scored ticks at 1,280 Hz (0.05 s warm and 0.4 s nominal scored per arm), two offered jobs/tick, 2,048 offered scored slots per mode. Real retained stock-derived compiler, 24 stock schedule oracle cases × five checks, exact descriptor response checks and gap/corrupt-tail/replay refusals PASS. Serial 2,018 timely; paired 2,044 timely (+1.29%), but whole-process CPU per timely slot 105.591→111.384 µs (+5.49%), paired first-ready hold p95 110–112 µs. Keep serial; no paired stock rerun warranted. Binary SHA-256 `5919f895373eda92fd0aacb67529663ac4547aa4b115f0b2159deabc4ea972b5`, evidence SHA-256 `df2a027f10498151e55340671c9d5017bcddf38e495c8b26201231550c4b8cb5`, Ubuntu compiler 13.3.0 (24.04 package); precise CPU/OS and actual full wall, power not restated. The revised 160.08 H/s/card model requires at least six aggregate issue slots, exact packed FP64/divide/sqrt, single-copy hot scratchpad banks, roughly 29.4M mixed HBM requests/s and 1.317 GB/s modeled payload, with only 1.144 ms/hash amortized noncore margin. Routed arithmetic, actual memory latency, fitted transport and power remain gates. Earlier ready-pair microbenchmark does not include pair formation and is not the crossover implementation. No physical FPGA action.

**V4 LDE/leaf fused SM86 compile-only:** guarded compile exit 0, independent manager/cgroup cleanup; three SM86 cubins, both fused kernel symbols and CUDA runtime linkage verified. ELF SHA-256 `64fc6897e3793d3220333496fef23e5b2fdb21ad4dbf6844fa547cb1c0e20d62`, sealed evidence SHA-256 `b95e5328f6b62dcde985c32779522bd799cb78929ef9d7038c48a6ff173d3d7d`. Source-level launch count 20→2 is not measured CUDA speed. Prior OCI failure narrowed to PID-controller fork rejection 12.701 ms after service start; enforcing ancestor/limit and residual remain unresolved, privileged diagnostic pending. No GPU execution, hardware count, run duration, watts or integrated proof acceleration established. Standalone 5.586× Merkle measurement unchanged.

**Native PRL enrollment and R6 review:** signed-receipt intake 36/36 offline pool tests; disposable signed V3 grant/notify fixture accepted and one-unit target change refused. Duplicate fields, nonregular and oversized inputs refused; no network or GPU. Real signed operator enrollment and issued target still pending. R6 exact decision sheet and replacement installation note staged, signing-lineage review verifies predecessor sequence 2; successor must use sequence ≥3 subject to issuance ledger. Maintainer technical/source-rights and guide decisions, separate signing and publication still pending; no new release. No new live acceptance, AMD, Windows or distributed-host qualification. Retained source and raw evidence remain private; documentation review did not rerun hardware.

## December 13 UTC — RandomX arithmetic and finite-memory gate

**RandomX v2 exact arithmetic, offline only:** independent integer/rational reference matched 3,800 packed stock x86 control records, 5,040 arithmetic lanes and four rounding modes. Three initial near-minimum-normal mismatches exposed signed-zero flushing; corrected model passed the original cases and expanded 512-case boundary grid. Synthetic operands; nonfinite inputs, exception flags and whole-VM parity remain open. Reference seal `612c220b3f07753bb78c154172de77abc5dea5227d6dff91b713a93b23eb8e33`.

Matched Icarus simulations (five-station packed radix-2 ring vs single-station serial) each passed 688 cases (676 pinned-stock, 12 controls); both lanes matched result bits, guard/sticky, exact residual, rounding, tags, hold/cancellation/reset. Both transferred in 56 nonstalled clocks; II 11 ring vs 55 serial. Simulation seal `a6fd3aeed2a94f5129879a04e88d3de7200badb22917fbedf0be163f5fa786c9`. First Yosys 0.33 mapping exited 1 in both arms before synthesis (packed-struct member width frontend error; failure seal `fb2cef717d2eadf99d351c80347791c61c271269f25f861805b6e0210c24b893`); released. Explicit bit slices preserved signed exponent reads and original vectors/cycles/controls; both frontend checks passed, seal `2f756ccc4de2e7f67aff09b07be186f3d4f0b5a9bc1114a689010f0ffddfb150`. Corrected matched Xilinx UltraScale+ generic mapping exited 0 in both arms, final reports and seal independently checked, manager inactive/cgroup absent/three locks released. Mapping seal `e46c47b684e1cb9a7a74fbb720d34c752287f3d4a46519d0c3d1db27b42fba5b`.

| Generic mapped primitive | Serial | Ring |
| --- | ---: | ---: |
| Simulated initiation interval (clocks) | 55 | 11 |
| LUT1–LUT6 | 2,280 | 7,249 |
| FF | 795 | 2,833 |
| Dedicated logic muxes | 404 | 437 |
| Carry cells | 136 | 255 |
| DSP / BRAM / URAM | 0 / 0 / 0 | 0 / 0 / 0 |

Equal-clock ideal issue/LUT ratio = (55 × 2,280)/(11 × 7,249) = 1.573×. At assumed 200 MHz and 37.485M packed operations/s demand, ceiling(demand × II / clock) gives **11 serial units** or **3 rings** (corrects earlier ten-unit estimate based on different assumed cycles). This ideal replication costs 25,080 vs 21,747 LUTs (13.29% fewer), 8,745 vs 8,499 FFs (2.81% fewer), before dependency stalls, routing or other engine logic. Three rings require at least 68.72% nominal issue. This is a primitive mapping proxy, not measured card throughput.

**Finite-engine gate:** retained 1,536-loop dependency replay at assumed 200 MHz with measured simulated 56/11 cycles lowered the 16-context uncharged execution ceiling from 161.93 to 126.16 H/s; model requires at least 21 useful contexts before noncore charges. Raw URAM budget 168 blocks single copy vs 336 mirrored (320 available). Replay seal `58d9de4fb8782ef688c68a59d1e64bb171dab95cb748f5fca7afdcd0c454c77b`. Implemented 21-context single-copy finite reorder/HBM scheduler passed 1,536 stock-trace samples and 590,306 ordered non-NOP retirements, reply-cutoff controls, exit 0. At assumed 200 MHz/60 HBM clocks, 133.80 uncharged / 132.16 charged modeled H/s, hypothetical 24-clock arithmetic only 147.22 charged. Seal `f91056906d061e9b54d146f99d5bfb9791ab5ac0979e60e202fcc25bd36af548`.

Three-station exact radix-4 RTL passed 688 vectors plus residual, rounding, hold, cancellation and reset controls (exit 0); valid after 27 clocks, transfer 28 clocks, II 10, vs radix-2 transfer 56 and II 11. Seal `463a4d4c753eaea6dcb8d39bbd2404e4268c6242745809cd35a3c83fee2ba2f7`. No radix-4 resource map or routed clock. Subsequent host-only finite 21-context HBM replay (exit 0, exact 28/10 cycles) retained identical retirement fingerprint across 1,536 samples / 590,306 operations in each of four arms:

| Assumed HBM latency (clocks) | Control modeled H/s (charged) | Colored modeled H/s (charged) |
| ---: | ---: | ---: |
| 60 | 145.71 | 145.69 |
| 120 | 112.50 | 115.09 |

At 60 clocks coloring cut full-channel refusals 78.7% with no meaningful throughput improvement. HBM replies accounted for 42.09% / 63.83% of no-progress context cycles in respective controls. Best uncharged rate 147.70 H/s remains below the 160.08 design gate. Charge includes initialization, host service and link serialization. Replay seal `726a2239a27089d77dedc1fa73240b2ff62d9f3b8b2c2de23690189779ab82eb`. Preserve radix-4 RTL; hold mapping escalation, Vivado and further coloring until a dependent request-to-reply latency improvement passes exact stock trace and finite queue controls. No physical FPGA was programmed or measured. Exact host CPU/OS, elapsed/warm/scored wall and watts not restated; no pool shares. Earlier conditional combined CPU+FPGA projections remain historical models, not validated rates.

**V4 paired SM86 comparator:** guarded closed-device/no-network compile exit 0; split and fused symbols in SM86 cubins and CUDA runtime linkage verified; manager/cgroup release checked. Exact ELF SHA-256 `c7ed38b4a0dbd76933da109c33b6f66fc0dafbc63ad39667b4e0c87668a59617`; terminal seal `82fac138ce6452b94f275959b9dd1afa4b7112c761674114741555296a86aedb`. Host shim exact parity, partial work/absent custody refusal and four offline scorer controls passed. Planned same-context 1×256 trace / 3×256 auxiliary shapes, 16 alternating pairs per role, shared buffers/events, cold init separated, synchronized transfer-through-digest and device spans; not executed on GPU. Scorer binds exact ELF and post-compile receipt, refuses invocation replay; three focused controls passed, seal `e68435072cb5924ed25fa7c98032c4fa63157d4ad81f5ea97050080d87750ba8`. No GPU timing, hardware count, CPU/OS, compile duration or power restated. Authenticated no-device OCI residual read, isolation qualification and separate device admission remain required. No integrated acceleration claim. R6 review and native PRL operator target/enrollment gates unchanged; no new AMD, Windows or distributed-host result, no release/signature change. Source and sealed artifacts retained privately; this documentation review did not rerun hardware.

## December 13 UTC — RandomX mapped resource gate and CUDA isolation

Developer-reported results through 12:21 UTC, cross-checked against independently reviewed source-bound handoffs and retained commit records. All new RandomX results below are CPU-host simulation/replay or generic xcup mapping, not measured FK33 execution. Exact host hardware/OS and watts not restated. No pool shares or proofs.

**Causal memory replay:** current-iteration dataset read advanced only at its derivable address boundary; 590,306 ordered retirements and matched payload traffic preserved. Host-only run exit 0 in 4.189 s; 21 contexts, hypothetical 200 MHz, host/link/init charged. Separate cancel control charges a discarded 64-byte payload and retains queue occupancy. No future-address oracle.

| Assumed HBM latency | Control modeled H/s | Causal overlap modeled H/s | Modeled gain |
| --- | ---: | ---: | ---: |
| 60 clocks | 145.708 | 147.981 | 1.56% |
| 120 clocks | 112.495 | 115.107 | 2.32% |

Retain causal overlap; private-tail reuse census only 10/5,898 prior words (0.170%, exit 0 in 0.448 s), park that cache. Replay revision `311acdf6838478d72c494b8bbe6678237e08af17`, seal `2be49b1017282cf131751b53d3202c08ff71492a5dbe3a62744821b116b721ef`; census seal `745d500d94f6002f71458f187532b2a22f29cd14406462d8c320ddd76f01e3ea`. The original 160.08 H/s design point remains a planning reference, not a cooperative economic break-even threshold.

**Matched radix-4 map:** lowered RTL passed 688 vectors and exact cancel/hold/reset controls. Both guarded Yosys xcup arms exit 0; 38.215 s from GO to terminal/release, three locks independently released. Exact retained radix-2 control reproduced.

| Primitive | Transfer / II (simulated clocks) | Logic LUT | FDRE | CARRY4 | MUXF7–9 |
| --- | --- | ---: | ---: | ---: | ---: |
| Radix-2 | 56 / 11 | 7,249 | 2,833 | 255 | 437 |
| Radix-4 | 28 / 10 | 6,346 | 1,813 | 555 | 1,315 |

Both use zero DSP in this map. Radix-4 uses 12.46% fewer LUTs and 36.00% fewer FF; LUT×II falls 20.42%, equivalent to 25.65% higher ideal issue/LUT at equal clock and utilization. Carry and wide-mux growth may constrain routed frequency. No placed timing or board test. Source-bound map record `cb68dae7463991625d7c8bd5bf346aa8ef233dea`, seal `907c9cd0fd0b1ff641e362839f7627f39c7dcb6e542eb33c3f1c6c3fe9518007`.

**Ordered HBM/context protocol:** standalone four-outstanding-read AXI3 RTL synthetic-peer simulation exit 0: 11 AR, four AW, four W, eight valid host retirements, ordered write/read fencing, cancel and malformed/late replies. Seal `0da772567cf1ef86ff1efa31da7c50f147ff49cb565e37ca80ac14e686e60bb9`. Standalone xcup map exit 0, released: 2,555 logic LUT, 2,134 FF, 11 RAM32M16, four carry, 50 wide mux; seal `442e2f0a9c6c45c759fcc690f6db570293ecdfb890cb86e03815e6a56accbc01`. Integrated eight-logical-channel Icarus fixture exit 0: eight simultaneous stock-derived dataset replies, tagged exact arithmetic, hot-context isolation, cold RAW, cancellation and late/idle poison controls; 17 retirements in 142 directed cycles. Synthetic peer and one-issue/four-retire-slot fixture, not stock VM hash execution. Revision `e346506d2174fe3b34c6bff7a5f5516786269416`, seal `b0095820257e20a5cfe6ffb7782f1bb77d5d820ba90bd408be5ec849dd1f2458`.

Separate octant-only map exit 0, independently released, 18.111 s GO to terminal; shared top 1,763 logic LUT/7 FF, eight-controller hierarchy 22,427 logic LUT/17,079 FF/88 RAM32M16, 37 carry/603 wide mux. Delta versus eight standalone controllers 1,987 LUT (1,763 shared + 224 child remapping). Add three separately mapped radix-4 rings: partial component subtotal 41,465 logic LUT, 22,518 FF, 88 RAM32M16, 1,702 carry and 4,548 wide mux; not a full integrated map. Record `f5bc670a9a99e40c947ba57cb4b09015a1aa95fd`, seal `637aacdaba2457cc3cf020228eed8a589fe3a63cc6b0b9142a5200f38e3bfa38`. The dataset + 21 cold tails need 2,219,573,184 bytes before other state; eight 256 MiB physical windows total 2,147,483,648 bytes, short by 72,089,536 bytes. Eight logical ports require qualified larger physical aperture/interleave. Separate 86,016×64-bit byte-masked hot-bank inference **failed**, exit 1 before primitive techmap/structural verification (19 internal wrappers vs assertion of 21); neither is a mapped URAM count. Released; seal `5943fe451f49a166692c68cd73601495d2016634ca5864c8332b6462faf62172`. Verify retained row/byte coverage before a correction. Remaining FP/AES/VM, context/hot banks, CDC, fitted HBM/PCIe, full resource fit, timing and useful work remain open.

**Conditional power gate:** derived from the already published physical CPU crossover with simulated FK workloads, no new physical measurement. At hypothetical 148 H/s/card, modeled gains holding the other CPU core at its control rate are 10.72–10.82% (one) and 21.48–21.84% (two). Conservative minimum H/s per card for equal system hashes/J across both matched comparisons:

| Added total wall power | One card | Two cards |
| ---: | ---: | ---: |
| 5% | 89.95 | 59.15 |
| 10% | 140.69 | 86.10 |
| 15% | 191.43 | 113.05 |
| 25% | 294.25 | 166.95 |

Model revision `9d0644d0e4f3cb7c2ba473cc41c43be453c5e4bd`; actual incremental watts, cooling, accepted work, fitted rate and alternative workload economics unmeasured. No full Vivado/device escalation justified from these components alone.

**V4 CUDA isolation:** attended read-only eight-second OCI inspector exit 0: one stable empty residual, no matching or unreadable process or device entry; original terminal inactive and cgroup absent independently confirmed. Four offline release-fence controls passed; empty runtime list alone insufficient when residual bytes remain. Scoped cleanup staged, not performed in the reviewed handoff. New shift/mask indexer CPU parity passed and NVCC produced ELF, but static acceptance exit 1 (capture limit and calls remained in both fused bodies); new ELF held. Prior paired ELF preserved; no GPU execution or timing. Isolation and device admission still required. No new R6 release, PRL operator enrollment, Windows/AMD or distributed-host qualification. No raw logs, device/host identifiers or private links published. This review did not rerun hardware.

## December 13 UTC — RandomX vendor bank and stock VM context

Developer-reported CPU-host RTL simulation and retained source-bound records through 13:20 UTC, independently reviewed by the coordinating worker. No physical FPGA or GPU executed these new fixtures; host model/OS, warm-up/scored mining time, watts and pool counts not reported. No change to earlier physical measurements.

**Single hot-memory bank:** the earlier inference wrapper-count failure was followed by an exact structural map to 19 URAM288 (18 nine-byte masks, one six-byte mask, five sideband FF bits). The first vendor simulation failed held output during a page-1 masked write: shared enables caused other macros to read. A per-macro enable correction passed 693 reconstructed edges, then two continuations failed at JSON identifier collisions and missing primitive parameter declaration respectively. Names-only graph-equivalent correction and pinned declaration reattachment resolved those frontend failures. Corrected readback, physical port bindings, 102,144 write-enable and 1,995 read/idle checks, Icarus compile and unchanged AMD UNISIM simulation each exited 0: 21 pages, 42 boundary rows, 168 masked updates, held output and no cascade warning. GO to terminal 6.048 s; enclosing wrapper exit **127** (missing log-check utility), preserved; independent replay of both predicates on original sealed stdout passed without rerunning simulation. All three locks released, no active cgroup. Source/evidence revisions `baa545b`, `153e6aa`; runtime seal `a704262d23418c79be6d769b527c7fc053b5ca3ae63ecd910370dd76618f1fcf`, postflight seal `e51377c00c5d4eab5e1be5651011a06f01c695bc47970b1c198f3040febe5231`. Eight copies would budget 152 URAM288 and 40 sideband FF, excluding steering and additional enable logic; not an integrated map or routed result.

**Physical-netlist context attempt:** one mapped vendor lane plus seven behavioral lanes compiled under a 40 s CPU-only envelope; supervisor stopped it when full I/O PSI rose from 0 to 6.34 (existing +1 bound). Manager exit 0 does not establish success: wrapper failed, vendor log empty, no fixture verdict. No pressure attribution or retry; independently released. Seal `0fb2ee7910ef3c56ed6e78a398aeafba57fb38170c06a410ab786f1b0ea86ad4`.

**Stock VM and floating-point context progression (all offline Icarus/native stock oracle):**

| Fixture / source revision | Outcome | Reported wrapper time |
| --- | --- | ---: |
| Integer prefix `9e2d571`, composed context `494ca8d` | Five exact stock retirements, two calculated addresses, store word and full 512-bit register state match; two hot readbacks, cold read through logical octant against synthetic peer; cancel drains with zero stale retirements | Not restated |
| Two-context shared seam `299c25a` | Seven stock retirements and both 512-bit states match; six simultaneous issue contests, 13 total fixture retirements; younger cold reply held in order, same-offset hot isolation, two-address cancel/drain and fresh epoch with zero stale retirements | 1.403 s |
| Packed FDIV_M / FSQRT_R `434711f` | Two independent stock operands/nearest-even inputs, exact packed results; held older result, two canceled tokens and fresh epoch pass; simulated transfer 28 clocks / II 10 | 1.339 s |
| FDIV_M operand formation `4b32da3` | RTL address, behavioral hot load, signed conversion and entropy mask feed ring; both complete 512-bit e-banks match stock; load fault, stale/wrong-phase reply, post-launch mutation and cancel controls pass; captured rounding input | 1.401 s |
| Executed CFROUND `cef62d4` | 5,533 stock capture records match; two actual mode transitions at iterations 160 and 1,024 drive exact packed FSQRT. Original ring emitted a canceled internal token after reopen; context rejected host retirement. Derivative makes cancel validity and epoch explicit; stale transfer suppressed, unchanged 688-vector suite PASS, simulated transfer 28 / II 10 unchanged | 2.435 s integration; separate regression time not restated |
| Packed binary64 add/sub `326d760` | 1,060 stock SSE2 synthetic/boundary packed rows, 2,120 matching words, four rounding modes; three simulated transfer clocks, II 1; held result, two younger cancellations, unrelated retirement and nonfinite refusal pass | 0.093 s |

All successful fixture wrappers exited 0. Stock prefix seal `7cd6b7b48769ef4ea27080dfe6325cd99c40f7d497ed766a4287a6c25fff8fde`; composed seal `1451c5e7d86f532d21f01983410d865c7ebf7ed48a98c929bd7b8fd2f1c94001`; two-context seal `8c85d8077ddd24973483f7a7d82d4ea5473c631687cd6aa97d73f0bc7c319460`; packed retirement seal `8dd01c489d653f7ba88c392463f456ff1f1e93c9f54ebdc8465d4a3b98455b21`; FDIV seal `9bdc5930470898ea8e3752dbb4ff2d88191fac4a7ee8f2df41fcb7ac157ae38a`; finalized CFROUND seal `a9c297b3fd72dd6201bca465f4cc1376b1091123f417bdccd639030535fb420c`; add/sub seal `d7e9d011477e326cc49dfa803c1e86099a47ddeb68eec1f5be0ed3f32e9e85b6`. Add/sub memory-form conversion is fixture preparation, not integrated RTL load; 3,173 LUT screen is provisional, not measured mapping. Cancellation derivative is not newly mapped; previous mapped counts apply only to original ring. Behavioral hot memory and synthetic peers in successful context fixtures; whole VM/FP/AES, physical aperture, full integrated fit, routed frequency, power and physical mining rate remain unqualified.

**V4 CUDA:** the previously staged attended empty OCI residual removal and independent absence check both returned 0; original inactive process and absent cgroup reconfirmed (review revision `d96e4f0`). Cleanup closed, not full isolation qualification. Separate one-use no-device PID-controller diagnostic prepared; not yet executed in reviewed evidence. Paired SM86 physical execution still requires isolation and separate device admission. Newer ELF static failure unchanged. R6 maintainer decisions and optional PRL operator request remain pending; no new Windows, AMD, distributed-host or live pool result. No signed release or graphic change. This documentation review did not rerun hardware or simulations.

## December 13 UTC — RandomX resident contexts and owner-local reads

December 13, 13:22–14:20 UTC: reviewed retained source commits, handoff records and coordinator-verified seals for bounded CPU-host RandomX v2 RTL simulations and one generic size map. The following are component correctness and finite fixture cycle measurements, not full hash throughput, physical FK33 timing, or measured mining performance. Successful wrappers exited 0; full elapsed wall times, host model/OS and measured power were not restated in the reviewed summaries. No mining warm-up/scored interval, shares or proofs apply.

| Exact retained source revision | Scope and outcomes | Simulated cycles / mapping |
| --- | --- | --- |
| `0eda6748ba25b1a039a312217140e34b48e25f8a` | Exact packed add/sub generic xcup size map, source matches stock-qualified RTL, clean terminal and release; **area gate FAIL** | 4,136 logic LUT, 514 FF, 128 CARRY4, 2,212 MUXF, no DSP/memory; 963 LUT above provisional 3,173 screen (+30.35%; 23.28% reduction from mapped count needed) |
| `b2fbf69e94a712c9c04ef4becb283f4d724c3714` | 260 add + 260 subtract raw-word stock-helper cases, 304 signed conversion checks; all matched; staged and arithmetic cancellations, held output and fresh epoch PASS | Four transfer clocks, II 1; already matched aligned word supplied, not full load integration |
| `3e433b8af0affd733b64ac8b4626e3d782af5498` | 784 stock SSE2 packed multiply cases (1,568 exact words, including 512 tiny-product FTZ cases), four rounding modes, held/cancel/nonfinite controls PASS | Three transfer clocks, II 1; two direct 53×53 multipliers unmapped |
| `96afc3bdec1964d3ed872d84d592e5c5a6399273` | Eight-slot shared add/sub and MUL queue: 23 accepted, 22 captured, 21 exact ordered retirements, two cancellations, nine dual captures, full-queue backpressure, overtake and canceled-slot reuse PASS | 3–8 clocks capture, 4–13 retire; single retirement port; full recovery wrapper and size unqualified |
| `36c7b95273c43c34bf668df8205805e80d874ec6` | Stock capture matched 401 archived rows; all 12 packed FP registers matched across five writes at PCs 44–52, including true PC50→52 dependency; four intervening integer instructions native-only | 4–8 clocks to writeback, eight dependency-blocked and four held edges |
| `3e7d56b7f13edafc6ae7ebb21a01978e67ea090e` | Actual CFROUND from live captured R0 and PC40 FSQRT writeback; 865 archived rows matched, all 12 FP registers exact; two canceled epochs produce zero writes; intermediate instructions native-only. First phase expectation failed, checker corrected without RTL change | 28 ring clocks, 34 issue-to-commit including four held edges |
| `aafdf32a684dd5d3ae35d68c34cfe7418477eace` | Shared MUL/FSQRT arbitration on two independent stock witnesses: eight accepted, six bit-exact ordered retirements, two cancels, three aligned arrivals; unrelated/held result survives | 13 sink stalls, two serialization edges, max five clocks valid-to-capture |
| `e6b0eb5e68e070762968eae913cf6e7b22f7ea86` | Stock PC12 FDIV_M through actual logical hot-word load, masked divisor and shared architectural queue; four cases, eight final FP banks and five commit identities exact; load error, wrong phase/tag and cancel produce zero divide writes, unrelated FMUL preserved | 38 clocks to commit including two held cycles; seven younger-issue stalls; behavioral memory |
| `b659ed362ec86d87fed08cd0e474d2c301c14d90` | Native capture matched 5,526 archived rows; RTL real branch taken, integer multiply, branch fallthrough (303→302→303→304); full eight-GPR state exact, 11 wrong/stale offers refused; canceled write suppressed | 1–5 clocks to commit; serial decoded context |
| `4ed32ca85f068344e304cd18b4e9f438038575eb` | Two compiled descriptors loaded/sealed once; two exact autonomous paths, six full GPR banks, three cancel phases with zero stale publication; no per-instruction host offers; prior native capture reused | 10 fresh / 17 held clocks open-to-terminal |
| `4fc3a141c265caa9ad01a5afe7162d5731a466e9` | Five sealed stock integer/memory descriptors: 17 issues, 14 full GPR retirements, two completed contexts, five STOREs, four logical AR/R pairs; actual RTL address derivation, stable stalled AR and canceled load suppression PASS; accepted STORE remains in behavioral RAM after canceled architectural retirement, neighbors intact | 24 fresh / 36 held clocks; no rollback of accepted STORE |
| `3c02e7eba0b65c19cf7885729f2e7ff6c571cc91` | Seven descriptors, two autonomous resident contexts over shared logical memory: 26 issues, 24 exact GPR banks, eight AR/R pairs, six terminals, two canceled replies discarded; first final census refused due to Icarus compound-vector count, corrected checker only with same DUT/stimuli | 28 fresh / 36 held pair clocks; reverse returns expose head-of-line wait; older live peer finishes five clocks before canceled younger response drains |
| `500fc30667a38f882a1636dbcc74139fc2539c6c` | Matched baseline/candidate owner-local read A/B, both arms 24 exact GPR banks, six terminals, eight AR/R pairs and two selective drops. Five directed barriers pass; initial write-barrier expectation corrected in checker only | See comparison below |
| `a8bd134f3a73bf661445066807a2d073f54bef78` | Matched actual response/control cone frontend checks PASS, 52 identical top ports and unchanged HBM/hot-memory leaf interfaces; retains real selection and metadata. Size-map request staged only | No new synthesis, mapping, timing or device execution; fresh admission required |

### Matched read response latency (simulation only)

Both arms use identical stock witnesses, AXI return spacing, unchanged payload storage and physical-memory abstractions. Only the authorized adjacent completed private cold single-beat read of a different owner may bypass the older incomplete read; write/RAW, same-owner, missing-authorization, error and held-selection controls preserve order where required. Allocation and reclamation stay ordered; canceled accepted protocol traffic still drains; no payload storage or queue entries added (nine logical metadata bits added).

| Directed condition | Baseline → candidate reply-to-younger-retirement | Reduction | Reply-to-peer-terminal baseline → candidate |
| --- | --- | --- | --- |
| Older live read, returns 5 clocks apart | 9 → 3 clocks | 66.67% | 16 → 10 clocks |
| Older canceled read, returns 17 clocks apart | 21 → 3 clocks | 85.71% | 28 → 10 clocks |

The candidate does not increase demonstrated physical memory bandwidth; the old allocation stays occupied until drain and the registered ingress still has a one-request-per-two-clocks bound in the tested composition. No extrapolation to whole-VM H/s is justified.

Retained evidence manifest identifiers: add/sub map `840cc406e6b5e4d37f18d3d6b600cd76eb1019bc9db9543195a30d337d6b81fa`; multiply `f838aa78efa7a2949c021c8b1bdf30d80fb0d54b61f529ab785e28851430607d`; shared FP `a44f186ad3b0e1ed4773de0517803c619f5ec67b1d368d334ea743726c57adfb`; stock FP writeback `2606cd36b3661ffb0d589f744acb1d672348e7235eb2e1fa5129435689a6ea21`; sqrt `bea42fd80cbaae908a1ca9ad736117e896ceb176fe845157bea382aeb5f14e9c`; arbiter `cdd205e32f347c0b51c0dd0560dfeac829031bc7201e59a87f51a66e8e28a3a8`; FDIV `eb52dc1da034956e0d9e37df035ecb5c50782d413148c8be700c35f4e65d4619`; branch `44845646ba571df200f0db0134170733056199b55fbf9cde78f825b85673aafc`; branch fetch `5c16b7283680d3ba759e4e11ce49f517bfb603d6334deef048f481f34194184f`; resident integer/memory `b904cb29bd3cb5b1881276b326c26ab2df61e6afd6fe1c9f5cd3b4aed8114f5f`; dual contexts `cc96abaa0b046e5308617903a946bb3298de276c781ec8d00420a6abf5f73a2e`; owner-local read `bd0ab9d2d2bb4915621cb5e25e50c174ff1531bec464cbcf3297f9ac256b561e`. Raw evidence remains private; these identifiers are provenance, not public build availability.

Complete VM decode and branch/memory/FP integration, full resource fit, physical memory aperture, fitted frequency, power and measured FPGA mining remain open. No new PRL, FP8 GPU, Windows, AMD, distributed-host or release qualification. No stronger comparable physical mining result; graphic preserved. Documentation review did not rerun experiments.

## December 13 UTC — RandomX resident admission and stock instruction prefix

December 13, 14:28–15:20 UTC: source-bound developer and independent coordinator readbacks cover CPU-only RandomX v2 RTL, generic component mapping, and a native diagnostic encoder. No physical FPGA or GPU was used; none of these are mining rates. Exact source revisions and retained evidence identifiers follow; raw evidence remains private.

### Logical memory, admission and host preparation

| Retained source revision | Scope and result | Duration / resource boundary |
| --- | --- | --- |
| `bc5fd040618858d9f8cd42e9e9916c4a51055e3c` | Matched two-owner control/response cone generic size map: 3,706→3,218 logic LUT (−13.17%), 1,298→1,281 FF, 58→66 CARRY4, 1,057→1,217 MUXF, identical 22 RAM32M16, one hot-memory and one HBM leaf in both arms. Both maps and scorer exit 0, three locks released. | 46.254 s GO to terminal; no placed/routed timing or full engine mapping. This completes the previously staged matched map, not the separate FP add/sub area gate. |
| `ee7d571df73733baea5447eebfdaf05764e52ed4` | Four logical owners, 262,144 beat origins checked; 17 tagged publications, five early. Three peers publish while canceled oldest retains its AR/ID and slot until drain. Same-owner, held-selection, wrong-epoch, authorization and STORE/RAW barriers passed. Two stock-derived and two synthetic owners. | Logical aperture only; four-owner mapping not done. |
| `10e8d02247a376bec305260d81bd5efdaceab42f` | Same-fabric owner replacement: canceled response dropped at cycle 14, occupied slot fences replacement through cycle 20; higher epoch admitted at 23 with unrelated owner live, fixed transport epoch, old/equal epoch/tag refused, peer replies and accepted STORE preserved. | CPU-only fixture, exit 0. |
| `93e4eebe123d4f3c8711bfba44470cf2fd70033d` | Atomic sealed resident program admission; incomplete/mixed-epoch image refused, complete image stays closed until old slot drain; frontend and transport reopen together at cycle 42, peer held. Nine exact stock banks including replacement's five instructions. Initial timing stop corrected in stimulus with identical RTL. | 70 fixture clocks, exit 0. |
| `decc78a334ed026ae46090019ace7fd92f8f11c9` | Diagnostic host-frame receiver: 733 captured bytes, three positive frames (85/37-byte types), 12 staged words, nine exact full-bank retirements; seven malformed, stale, duplicate or aborted offers stage zero words. Drain-gated replacement, peer survives. | One byte/fixture clock; seal 7/4 clocks after last byte; replacement 97 clocks from seal including deliberate waits. Not production link or scheduler mailbox. |
| `94fb541772587d5c6a6933440f88e4414473103d` | Native encoder exactly matches three generator/RTL frames, paired concatenation, 16 invalid controls preserve destination. First compile refused by `-Werror`; corrected const-reference build passed. | Two ABBA timing blocks, 32 warmups each, 512 timed samples/block (256 per arm), same two owners/122 bytes/sample, one affined CPU. |
| `ab63ab478ab555eb258a62f7bb0574e03f88151c` | Stock current dataset-address witnesses match; detached EARLY tickets fence owner replacement through correlated drain. Three modeled AXI requests, seven beats, zero detached publications; unrelated peer/STORE and stale/duplicate/error controls pass. Earlier trace and manifest refusals retained. | 34 simulation clocks, exit 0; resident dataset claim and matched early/demand timing held. |
| `96726f934b99dfce7008feb8c5a6043bd7878c0c` | Native stock program-0 first bytecode iteration oracle: all 384 dynamic PC steps, 99 archived events, full GPR/FP/mode at pre-XOR fence, distinct current/future pointers, exact 64-byte light-oracle dataset item, seven invalid controls refused. Compiler/linker warnings retained; runner exit 0. | CPU oracle only, not full resident RTL iteration or DATASET execution. |

Matched native diagnostic encoder medians/p95, singles vs paired: complete warm local file path 10.2925/11.110 vs 5.330/5.808 µs (48.21% lower median using raw median values); thread CPU including clock calls 10.6675/11.477 vs 5.6555/6.161 µs. The paired path opens/parses once, singles twice. Same prepared input encode/copy 99/116 vs 87/104 ns (12.12% lower median, only 12 ns absolute). Timer costs retained. These are local diagnostic timings, not production compiler, link, system-energy or mining measurements.

### Resident stock program-0 prefix (CPU-host RTL simulation)

Each row is a separate bounded fixture extending the same stock prefix, with counts across its positive and negative arms (not additive and not unique hashes). Earlier isolated tests were not necessarily replayed. The positive path explicitly stops before the next unsupported opcode; 384 dynamic steps in the separate CPU oracle are not a resident RTL completion.

| Exact retained source revision | Newly joined instruction(s) | Full-bank matches / persistent accepted stores | Positive open-to-stop clocks / next unsupported |
| --- | --- | --- | --- |
| `0bd03de4bab1a6347692957b0f83f86607a6f9fa` | PC5 FSCAL_R; held cancel suppresses private result; two initial native opcode/operand probe refusals retained | 11 / 3 | 37 / PC6 FADD_R |
| `04ca1cc79031dfaa7d58bc767ccf8b1a9ff49e93` | PC6 FADD_R using frozen packed add/sub, live banks/mode; held and in-flight cancel pass, three-clock pipe | 19 / 4 | 44 / PC7 ISUB_M |
| `a71742f40e1723706b8c8c833ab88c37cf6f16a6` | PC7 ISUB_M, exact derived hot address/tagged word, held cancel and failed reply suppress subtract; initial compile and injected-error checker refusals retained, corrected stimulus/assertion with unchanged execution RTL | 22 / 4 | 50 / PC8 IXOR_R |
| `d008f25f4e28c00162e37f6fc3bfaaa74e0f6489` | PC8 IXOR_R (register form), PC9 FADD_R; malformed immediate refused, held XOR cancel and prior load fault pass | 25 / 4 | 60 / PC10 CBRANCH |
| `76f1a3e00ae648a59e816f4ac4f4b9c3ba36bd80` | PC10 CBRANCH actual fallthrough, atomic GPR/PC/path commit, old-path offer refused; PC11 ISTORE persists, canceled successor suppressed | 29 / 5 | 70 / PC12 FDIV_M |
| `a374188047199d1ebbdc33a4acd915858900c969` | PC12 FDIV_M uses exact tagged hot-word load, stock conversion and unchanged radix-4 ring (both returns 28 clocks); PC13 ISUB_R. Held/in-flight cancel and failed-load controls suppress unpublished results. First testbench syntax refusal (exit 78), corrected fixture same generated DUT and ring. | 50 / 9 | 120 / PC14 FADD_M; total fixture 421 clocks, zero PC14 issues |

All successful prefix fixtures exited 0 and released. Retained evidence manifest identifiers, in table order: map `b4b0d1f55edc158cd61c12151a5269a1492ada6d3dbfc164771fa826b6ceb0fe`; four-owner `14ef69e34abf9c5e56673ad0ca703e720233a53f2229fcfcdf11c901f9be4728`; drain `e15ffbfb1c78f93d13633df587be47dc94ddc842de66b2cacafa74398f401ba1`; admission `332588ef4a73981574946d46cf777704129d26f8db5dc57f6fd1e230bb6ce2d7`; frame `df2dc057b648748de002d63dcd71fd8a94eb43bca08cfb53d33d8ce3be876ab9`; encoder `97bb30eb38fbb8d6da63847a990a349f6ff682beaaccfa36ecd0189ce637dc0b`; ticket `3a8ece4e5c2268b01509beb301457ad03e4bdc15fd022f7018f5eccbf53254a9`; oracle `257e20b869e8330074ec99681b192eb75926072306108d4f3bc86e9c0859a223`; prefix `df436e561336f6cbbe7a252328c236298c4565ae7c500d5aca06e12233dc7635`, `c4091239253ca6824030768bac7473ca2d9fc1613c98c0407848d4f5c9815318`, `22d76a13890da837d0797b77155960435865650b2242ff14c2ec9063662edd5a`, `beecfc179221d4afc4be5067533056da812cff377f1ad866a67bd6d4b624dc09`, `a9cfa053a58944a4c714a4e7b505545b657e814056c1d6cbbf53b3a09f019172`, `3293a7ec7543a931f6bd8890fd233bf8bf359771f05544b72679827b089aa290`. Source identifiers are provenance, not a publicly available build.

CPU model/OS, full wall times outside the specified map, measured watts/temperature, mining warm-up/scored interval, proofs and shares not reported or inapplicable. Full resident VM and dataset gate, physical memory capacity, full-card mapping, fitted timing, real link, actual rate and power remain unqualified. The prior attended CUDA no-device diagnostic allocation expired without new execution evidence; fresh attended receipt, isolation and separate GPU admission remain necessary. No new physical PRL, FP8, Windows, AMD, distributed proof or release result. Historical graphic preserved; review of retained evidence did not rerun experiments.

## December 13 UTC — RandomX resident stock bytecode image

December 13, 15:23–16:21 UTC: One complete captured stock RandomX v2 program-0 decoded bytecode image retired in resident CPU-host RTL simulation: **384 instructions in 2,487 simulation clocks**. Four directed cases matched 1,104 full architectural banks and 78 accepted STORE effects in 7,688 total simulation clocks. Nine-bit PC crossed 255→256 and held at image-end PC384 without extra issue or wrap. Behavioral cold reads and masked AW-before-W write with stable data/strobes and matching B passed; error/cancel controls suppressed unpublished state. This is one bytecode image, not a full RandomX iteration, hash, mining rate or hardware result.

The retained native oracle and CPU simulator fixtures progressively extend the same captured stock image. Counts are across each row's directed arms; prefixes overlap and must not be summed as independent work. Positive clocks measure open-to-stop, not wall time or fitted frequency. Successful runners exited 0. The final positive arm also checked cold reads at PCs288/308/367. Exact source and evidence manifest SHA-256 identifiers below retain provenance without exposing raw private logs or build availability.

| Retained source revision | Newly joined scope and controls | Exact banks / accepted stores | All fixture clocks | Positive clocks / next stop |
| --- | --- | ---: | ---: | --- |
| `604ad349a31e198f1c8aad29e46c5ad5ceba6ca1` | PC14 FADD_M, PC15 branch; tagged signed conversion, three-clock add, error and cancel controls | 58 / 9 | 495 | 131 / PC16 |
| `8904ecb553b075f972f6a8a7267eb4fbb795de77` | PC16 atomic ISWAP_R; both words and PC commit together, cancel and prior load error fenced | 47 / 7 | 390 | 132 / PC17 |
| `68a5c8a1ce9d320be756f072f68a106799d8c03d` | PC17 FSUB_R, branch and cold IMUL_M through PC19; three-clock subtract, held cancel | 51 / 7 | 430 | 150 / PC20 |
| `1d2ddb6e0aec143eee3838611c8349c8a084e24b` | PC20 IADD_M tagged hot reply; failed load/cancel fenced; prior fixture checked wrong fault PC, identical DUT on correction | 61 / 7 | 475 | 155 / PC21 |
| `100fbc07d320fea374bf4c3f15c595dbf2ee3063` | PC21 direct FSQRT_R (28 clocks, no load), PC22 FADD_M; distinct divide phases; held/in-flight cancel | 65 / 7 | 611 | 207 / PC23 |
| `d0ca45bf67d98258f1ef36e35b099f748cb1f053` | PC23 IADD_RS exact scale and displacement control, through PC29; held cancel | 53 / 5 | 513 | 271 / PC30 |
| `5b48a261877db547390ffd249e741cbe6edd4566` | PC30 unsigned IMULH_R distinct from signed, PC31 ISUB_M; held cancel | 62 / 5 | 589 | 281 / PC32 |
| `e48dbf2b18d4210898d020be09166e3af20a9f35` | PC32 IXOR_M through PC45; four arms, 12 modeled cold reads/replies, SLVERR and accepted-AR cancel drain; two fixture-only EOF/loader-width failures, identical DUT | 142 / 10 | 1,240 | 369 / PC46 |
| `02cefe7b6e70478aa693ef8ee2a17820c0102349` | PC46 FMUL_R, frozen multiplier, three-clock return; three arms, stale/held/in-flight cancel checks | 139 / 12 | 1,179 | 378 / PC47 |
| `ca4a22bd9cc90df56853ad2773808c4044803f46` | PC47 stock IMUL_RCP lowers to reciprocal low product, through PC55; three arms, held/pre-issue cancel, original precompile capture syntax refusal | 150 / 13 | 1,242 | 418 / PC56 |
| `a2db55f6e039e20a66d6688cec247e29745f00bc` | PC56 atomic FSWAP_R through PC61; three arms, malformed descriptors and cancellation | 174 / 15 | 1,353 | 446 / PC62 |
| `3f0747c09a9b252b5c6949271e5cd77b693d50ac` | PC62/68 INEG_R through PC112; three arms, seven-bit PC crossing, cancellation; two fixture path-score failures, identical DUT | 243 / 17 | 1,758 | 719 / PC113 |
| `29418fdd35faad59620e99bda7e2746b6ededa23` | PC113 FSUB_M through PC146; four arms, eight-bit PC crossing, tagged error and cancels; two fixture failures (missing variables and error-payload expectation), identical DUT | 486 / 32 | 3,300 | 966 / PC147 |
| `a5ef9586899da4e1900fbd53e29d849fad810cef` | PC147 IMULH_M through PC217; six arms, stock and separate synthetic high-bit control; cold load PC163 and masked cold STORE PC205; wrong tag, error, cancel, prior oracle immediate-rotate refusal | 953 / 72 | 6,568 | 1,449 / PC218 |
| `41064c8d4be4de2027e7b7e1acee920c4e9570ed` | PC218 IROL_R through PC239; three arms, stock count20 and separate directed zero-count image, malformed descriptor/cancel controls, cold read and masked write | 676 / 52 | 5,008 | 1,600 / PC240 |
| `c63c7d48cb90e8968c7d505f3cdde9139cd366c0` | PC240/248 ISMULH_M signed distinct from unsigned; four arms, nine-bit PC crosses 255→256; full captured decoded image retires, held image-end with no extra fetch/dispatch; correlated hot error and held/load cancel fenced | 1,104 / 78 | 7,688 | 2,487 / image-end PC384 |

Manifest identifiers in the same order:

- `604ad34`: `81b5fb32a112029026684fa29b0956d22e2ba144156e0d50d4db8d254532b2bb`
- `8904ecb`: `3a53f53a7996e776dbf318046415169da5211fb6c168b6a548b713fb07d4990a`
- `68a5c8a`: `e07ab500ef324b8b38c4850c9b45f64aaec331621e9a80b36720c076bb4099a5`
- `1d2ddb6`: `d82ae2650d0dfd4b4069dc3d627f314d449aa8e01c0933cb2ca6eccdedd6cdab`
- `100fbc0`: `b84eead86dd92bbb9318cbd17f3f7af9a643233e45638edc8911ddde45e77aa7`
- `d0ca45b`: `90ecffc4081de952f76100e99950daf69e1a42397cc3ed3428e98b8bdcc42cb8`
- `5b48a26`: `c29ca8d21f1bf8b9213b7e10a89211251f9441be831de9520c7ef630c05c6771`
- `e48dbf2`: `11c28a7fc7c9040ec116a24a6ec0cf5b0d49638969ed5ca3d6bee125c305c340`
- `02cefe7`: `afe3f3bb8e26425f66399d0f1b1a02e11b124537ff319ff7cf892b67dcf9c106`
- `ca4a22b`: `2de94edadd1d1783ccfe05f2bf3fac764960ea049782014957aeef993e47f5d7`
- `a2db55f`: `19fdbe89f42e1a8e951b1ae540a27f07ddaacb0bdc642146da62061e8beebc74`
- `3f0747c`: `c1d45c30b260bf742cdf77982dfa331594004c1f8acedf9e6a7cc3943e318c22`
- `29418fd`: `3d53074d632776ea69e7ca1e42ad4d616536d53b808014073a2a9853535d0f65`
- `a5ef958`: `448bf7eaa47208da9c8bff6b7821a612da5131a1afc9d442b5ee98a7cef4ead6`
- `41064c8`: `ed6b71e6fc8c4672d26e8bfb8bb4566f698330749c2f113fe9e352578f803dc5`
- `c63c7d4`: `178a6cc09ddc5d43cab50f4527c8880917823c4f39f1e4502ae9b14cf762ca62`

No DATASET join, scratchpad epilogue, repeated iteration, full hash, full-card mapping, fitted timing, physical HBM or FK33 device run established. CPU model/OS, wall time, mining warm-up/scored interval, watts, temperature, proof/share outcomes not reported or inapplicable. No new physical PRL, FP8, Windows, AMD or distributed-host qualification; historical graphic and signed releases unchanged. Review of retained developer/coordinator evidence and source handoffs did not independently rerun experiments.

## December 13 UTC — RandomX three resident iterations and CUDA diagnostic

December 13, 16:26–17:22 UTC. Three sequential initialized stock RandomX v2 program-0 iterations now pass through bytecode, selected stock light-dataset XOR, AES and both acknowledged scratchpad exit writes in CPU-host RTL with modeled memory. The third-exit fixture matched 1,152 dynamic PC/full-bank checks and 297 scratch events across three directed arms; one positive exit, AXI error and cancel/drain negatives. Each positive image retires 384 instructions. No fourth prologue, full hash, autonomous full-program loop, mapping, routed timing or physical FPGA rate. This follows the prior bytecode-only checkpoint. Native stock traces are scoreboard references, not expected register banks injected into the continuing RTL; sealed light-oracle lines feed behavioral memory. Counts overlap across fixtures and negative arms and are not additive independent mining work. Source revisions and manifest SHA-256 identifiers below are retained provenance, not public build availability.

| Retained source revision | Qualified scope and result | Simulation time and counts | Limit / retained failures |
| --- | --- | --- | --- |
| `fbade39e3c5dd45b27303034877e5b8614e65911` | At actual PC384, exact one-shot DATASET claim, item 7,863,575, eight native GPR XORs and full FP bank; stale/wrong identity, repeated claim, RRESP and ordered/detached cancel fenced | Matched 64-clock modeled first beat: demand 2,558 vs causal EARLY 2,491 clocks OPEN→release (67 saved, 2.62%); claim→publication 73 vs 5; 10,643 fixture clocks, 1,536 banks, 97 STORE effects | Earlier elaboration failure, feedback timeout and two fixture assertions retained; no epilogue yet |
| `7c57e161d292d3b97fa0396908c68ed9b2e3fda8` | First GPR exit line: two ordered full-mask 32-byte writes, matching acknowledgments, neighbors and preceding stores intact; pre/postaccept cancellation preserves only accepted effects | 2,508 clocks positive held sample; 7,901 total, 1,152 banks, 3 XOR banks, 72 prior stores | Earlier vector row unpack failure retained; FP write pending at this checkpoint |
| `a23beb76ddcf9b8dc66e4b6971a74589d2cddb43` | Stock CPU AES instructions match pinned software on all 16 key/lane rounds and final 64 bytes; RTL 54 round events, two exact published banks, held/in-flight cancel and owner/epoch controls | 16 clocks input→first visible output; full fixture clocks not reported | Isolated mixer, no mapped size or clock |
| `3d357fce3537add9ff529befb9706c96599e2552` | Both GPR ACKs gate AES and two ordered FP writes; exact native bank, pointers and cleared scratch offsets after final ACK/handshake; error/cancel preserves accepted lower half only where applicable | 2,530 clocks positive held sample; 10,518 total, four arms, 1,536 banks, 96 prior STORE effects, 8 GPR beats | First initialized iteration exits; next continuation still fenced at this checkpoint |
| `b1f7ba46fcf92aaac89df278e3f715f1fec96444` | Real committed first epilogue feeds second prologue, two correlated scratch lines, exact 2,050-bit entry via signed conversion and masking | 26 clocks scratch OPEN→entry; 8,090 total, 1,152 prior banks, 72 STOREs; zero second bytecode issues | Earlier readiness/epoch deadlocks retained; error/cancel drain blocks publication |
| `940f053a432cd499e0bda55f956251bebd7d72fc` | Actual reconstructed second entry feeds unchanged image after same-owner drain/fresh epoch; 384 PCs/full banks and 99 events (75 loads, 24 stores); seven cold reads, two exact masked cold writes | 2,491 clocks second OPEN→held fence; 5,445 total | Initial cold backing-table omission retained; second DATASET fenced at this checkpoint |
| `5eeb7975468101a6478f6d76be241efe5dbe367c` + line witness `f9d4fb85f5c27fdff8fb1ee6812fd88f188d5268` | Second dataset item 5,355,351, exact XOR/AES, pointers and four acknowledged cold exit beats; wrong identity/replay and error/cancel controls preserve prior writes | Positive publication fixture clock 5,514; 15,660 total, three cases, 1,152 first + 1,152 second banks | Two inherited negative-arm assertions retained; identical DUT; third entry closed at this checkpoint |
| `3fba62ad8b9ee64e2aa1fc65ca62447cc6f3f2c5` | Explicit immediate ordinal/same-owner/fresh epoch/drain handoff; actual second exit and two scratch lines reconstruct third entry. Early/stale/skipped/wrapped/out-of-range/wrong-owner/cancel refused | 1,536 retirements across two arms, both second exits; zero third-bytecode issues; full clocks not reported | Bounded handoff, not autonomous iteration loop |
| `d95bcf7416993aa55122bcad94312ceaf1182e77` | Real third prologue feeds unchanged image; 384 dynamic PCs/full banks and 99 scratch events (75 loads, 24 stores); seven cold reads and one masked cold write, earlier stores persistent | Full fixture clocks not reported; holds PC384 | Three earlier fixture-only failures retained (spent epoch, wrong scoreboard, arm-phase assertion); zero third dataset or epilogue activity at this checkpoint |
| `944ccebdb84493d14cdc409ec8ac27c1f1165e52` | Third actual PC384 binds item 24,062,309; exact XOR/AES/full bank, next pointers and both acknowledged 64-byte scratch lines; hot/cold writes, prior stores and neighbors checked | Three directed arms, 1,152 dynamic PC/full-bank checks, 297 scratch events; full fixture clocks not reported | Earlier fixture scored a bytecode store after a later native AES overwrite; corrected ordering preserves both checks. AXI error suppresses exit; cancel drains final beat; zero fourth offer |

All final CPU-host simulator runners exited 0 and release was reported; prior refusals remain retained. The matched EARLY result is **2.62% fewer simulated clocks** (67 / 2,558), not physical HBM latency or a mining-rate gain. The third-exit fixture independently verifies the same sealed image and 105 generated RTL files as the preceding run. One stock program's three initialized iterations are not the full 2,048-iteration program, program chain or full hash. Physical dataset capacity, full-engine mapping, timing/CDC and real-device qualification remain open.

Retained evidence manifest SHA-256 identifiers in row order: `a5d89686fcf28ec2726a40f45199e76ed8156ffc60f9cb7784ea9f31e377cafa`, `cdb1f1b4e48d2b131210b9c653115d15b09bf953d9676abe07d66cf71659cf88`, `d49adcf5f2145c57f68e72abb05df888a17ce695166c3ba3e04465431992cb22`, `616e0a7aa4ed387b394dd456ddca98e47ec50f67c09727b6b3fb887ff2abef47`, `536064325d40a0c43ab6d610d8a13d22fea6f71778225bbec82e3ed622e1f30b`, `96865c1eedfd28ceec884ed5105bd0c0a64b60c33ab24c798eba86ca20667f0f`, `31edfb9850676e9a2d94a37747d7f74b12a1041aeb825b6d2fc45879258e2af1`, `98cc97496d94d6d73235e0fc5a46923cf2b7df79bb3d2843ec2863f0447f4613`, `2e8c58e977223531027ca35a2d485cf985ed0760d3cd7451e6cdee729c57eb8f`, `efa748f84e4a4639320f73879e6dd1c7377934dee522558c7056f4a3a690697c`. Second dataset line SHA-256 `a2941fa6aad787e0244a224989e31474a4ed09e3baea07091aba43ce01b05dfe`.

**CUDA isolation:** The attended no-device CUDA isolation diagnostic actually ran but exited 1 after 8.010 s: the pre-GO argument-vector check refused; no counters, probe stdout or isolation verdict were captured. Exact refused argv was not retained, so cause is unresolved. Subsequent independent readback confirmed release. Offline correction is in preparation; no rerun or physical CUDA admission. Retained handoff revision `8905f2bf13f54d5ee13ee4c1007885e956e7f131`; owner and independent evidence SHA-256 `08222135f32167132bf2d773a6e5144f56de171894ecbcf455c28efc2646e9a5` and `88374958bf82acc89e14185932bf3dd2acbe4a376438d127587bb40248aeddc0`. No GPU kernels or timing, no speedup claim.

Host CPU model/OS, simulation active/full wall durations (except diagnostic), measured power/temperature, mining warm-up/scored periods and proof/share outcomes not reported or inapplicable. No new live PRL, native FP8, AMD, Windows, distributed proving or physical FK33 benchmark. No new release or comparable mining result; historical graphic preserved. Retained developer evidence reviewed, not independently rerun.

## December 13 UTC — RandomX digest-loaded jobs and scratch initialization

CPU-host RTL with behavioral AXI and pinned native stock RandomX v2 references; all final RTL runners exited 0 and were reported absent at readback. Independent stock jobs are not a chained hash. The following source revisions and evidence manifest identifiers retain provenance without exposing private logs or device identifiers.

| Retained source revision | Measured fixture outcome and scope | Simulated clocks / limits |
| --- | --- | --- |
| `2e75fb8d15516e46f35e003107b9765a2f660183` | One OPEN automatically completes three epilogues, 1,152 retirements per arm, 3,456 exact banks overall; third dataset error and cancel retain two completed epilogues each; epoch overflow/reuse refused | 7,675 success, 7,632 error, 7,634 cancel admission-to-terminal clocks; no fourth prologue; three earlier fixture refusals retained |
| `a654d3dea04636273dc21a24dd001a812af993bb` | Atomic 5,772-byte host frame, 384 descriptors, 384 retirements and exact exit; nine invalid/aborted frames zero resident writes/OPENs; premature or mismatched START refused | 5,772 accepted byte clocks + 385 to seal; 2,531 OPEN-to-drain clocks; reference ROM at this checkpoint, earlier elaboration refusal |
| `ad2f3b931e00eef6132ce5a620516a7412253b5b` | Trusted SHA-256 enrollment replaces per-image ROM; eight KATs pass; changed content, wrong enrolled digest and invalid framing zero resident writes; 384 exact retirements and exit | 11,622 receive clocks, 120 to digest, 385 to seal, 2,530 OPEN-to-terminal; enrollment remains trust boundary |
| `b9b40dfd1d0031ce6cd5d28ffff5cee535f9cfb9` + additive correction `2d84b72cd29227f4c45921b368be81348e7550ff` | Second independent image differs in all 384 words; previous digest refused; correct digest admitted; 33 exact banks, 11 scratch events, three persistent stores; generic CFROUND trap before issue | Trap at 241, drain at 245 clocks; no DATASET/exit; earlier native compile and RTL preview refusals retained; correction fixes terminal metadata from original logs without rerun |
| `93e360af56be2edbf026c67467829c38de4aa9b7` | Stock V2 CFROUND now reaches PC384; 384 banks, 91 scratch events, 26 stores; two stock nonqualifying mode holds and two qualifying transitions match; stale/cancel fences pass | 2,612 to fence, 2,619 to drain; dataset held; two earlier fixture failures retained |
| `fdbe2d62afa58dae645ddfcef8d1aa39671c6f02` | Second image consumes exact stock light item; all 1,152 banks across three arms, XOR/AES and four ordered ACKs in positive arm, 26 prior stores and four neighbors preserved; error/cancel zero epilogue writes | 2,607 to PC384, 2,666 positive drain; 2,622 error and 2,624 cancel drain; seeded genesis, one iteration |
| `cbd3476f0909874432e7f5a4ceae73ae26c55119` | Two independent explicitly reseeded jobs in one reset domain, 768 descriptor writes, 768 exact retirement banks, four ACKs per exit; 128-case release gate; all 384 old words intact after negative transfers; one verified invalidation | 2,547 and 2,672 OPEN-to-drain clocks; 44,928 bits each staging and resident store; two earlier fixture refusals; abort after invalidation requires coordinated reset |
| `a8073ae981915e3e0f30d31d7f8ff34b40fb0418` | Real modeled in-flight cancel waits for accepted write B response; 24 prior stores and both accepted halves preserved until reseed; fresh image exact 384-bank exit, four ACKs; duplicate response poisons transport and withholds release/replacement | Six held clocks refused; canceled terminal 12 clocks after cancel; two earlier fixture failures retained; unchanged replacement RTL |
| `90b7d0c492aca7660c97a14688f8b88c07359d13` | Two archived post-Blake2b seeds each produce exact 16-line/1 KiB FillAes1Rx4 prefix and final 512-bit state; nine prior scratch words joined, 35 accepted lines incl. canceled arm; canceled fourth write suppressed | Unstalled first/last/completion 1/16/17; host supplies authenticated seed, not full fill |
| `fc72d788571e3acadd2749782860cdc2364dc6ac` | Real tagged scratch seam: 90 RAM-line checks, 101 accepted stores, 99 matching ACKs; cancel preserves 96 bytes, bad tag 64 bytes, cancel at close 1 KiB; one OPEN after final ACK, zero retirements | Stalled final ACK/report 74/81, unstalled 64/71; initial compile exit 2 retained; 1 KiB only |
| `f5d63b113bb55fe4a5c8c1f652e970d53c37c886` | Native running AES state across logical hot/cold boundary generates four exact 64-byte lines; across two arms eight local and eight cold STOREs, eight each AW/W/B, zero AR; cancellation drains delayed B and preserves accepted data, zero OPENs | Positive last ACK 50 and completion 55; cancel held B at 51, drained 52 without eighth ACK, idle 55; behavioral AXI, not physical HBM |

Retained evidence manifest SHA-256 identifiers in row order: `e8cfa3ec346a89d19f653f0db8e4351ffc99cb28b3c3679c820a9dfe98dd4a3f`, `b46d1469bba4712e46e567a0cca9a951907b59ace19bf5cb045b5c8cb1be7820`, `1af82252211bcfdd25233132a17763b5407e8955d77f885922ab1e54330cff74`, `7322bd1486f730b3ed46210b1ed040b5a58e548da777034629811e603341df46` (additive correction `7584e5ff749e9ae516a5c8a1e840998d3747c9633773ba1b99cbec96f539218d`), `48c7e367d912a21219cc766d86abb73a17974382ce5cecdb029daa8eb7aff9ff`, `b97aaa82dd010c50ded22b9a64d289a2e711532eb3faea32ee5daa2f9b24d8a7`, `571e83c28d0be9fa1f024c7c16b68b55df0405773f55a04ec1daaffeaec8b65e`, `e80d670792990aa3c9d04c8a88562239c1280df6564c721f6f362d938c318290`, `99029ecaf8c1ab850796425c74eab73c778a0200c3714aecad43bdb42e0a18a6`, `5621232b2efebabdf9a8761a8062a5d1ca766d1c9d9828ed340b11d6a4afbcf3`, `e92fba43146f46ff065b1cb59c8d9f795a018ef9571c52f25ff0177b46547b8f`.

**Native CUDA:** compact SM86 compile-only emitted ELF and three cubins, then disassembly child SIGSYS; exit 1, no SASS from that attempt. Scoped retained-file disassembly completed but no-CALL verifier refused (four/six calls vs prior five/seven; instruction footprint +24.9%/+23.8%); exit 1, release confirmed, variant parked. Original comparator remains eligible only after isolation and device admission. Retained review `ce420c3f595c26c023ec0cbfff9a584f2ece7008`, compile evidence `c150e7a440fb28e344884e7d67bd929b85b5f31e15a3c63c7f9a644aa5db00b3`. Corrected R2 OCI gate passed eight offline controls; fresh attended run verified exact process/argv and cgroup then refused before GO on missing pids.max, exit 1; no probe, runtime launch or attribution. Release independently confirmed. Source-only coverage correction passed seven inert checks; no fresh attempt authorized or GPU admitted. Review `f0e08b1ed96d3e2327683866de1ec136a91fc166` and `50695513b7abb53a5d737b29e86b533b01dde38c`; owner/independent evidence `07f550da0f23d18372d269e7a87727f83c3920bf06a2438dfd229f63bdabcf68` / `0fe68ce83e4a74b9898ec022c6c6400c01b0adcd530765c2bd656d331eafd76b`.

Host model/OS, active/full wall time, mining warm-up/scored duration, temperature, measured watts and shares/proofs are not reported or inapplicable for these scopes. No complete 2 MiB fill, full hash, full-card mapping, physical HBM, routed timing, mining rate or GPU acceleration demonstrated. The current ZMR priority is complete stock hash parity, then a separately qualified and admitted single-FK33 live canary; modeled 100–148 H/s/card is a target only. No physical device usage, new release or comparable mining rate. Historical graphic preserved. Developer evidence reviewed, not independently rerun.

## December 13 UTC — RandomX full scratch and shared AES ingress

Scope: guarded CPU-host RandomX v2 (`rx/zecnero2`) native reference and RTL with behavioral memory, plus generic Yosys 0.33 xcup ingress size mapping. No physical FPGA or live pool operation. Retained developer evidence independently reviewed by LEFT, not rerun for this documentation update.

| Checkpoint / retained source | Result | Timing and limits |
| --- | --- | --- |
| `19947d759b56e550c410f37f730f1aa7e7f21dd0` | Authentic 2,097,152-byte stock scratch image exactly matches RTL; 65,536 unique 32-byte writes and ACKs, 8,192 hot stores and 57,344 each modeled AW/W/B. Zero bytecode retirements in isolated fill. | About 111 s isolated fill wall; final ACK 417,798, report 417,803, OPEN 417,806 modeled clocks. Guarded exit 0 and release verified. |
| `bfa44ee1eec6b237dd6b66b6ee6932d4bc2c44a1` | All 2,050 entry bits reconstructed from sealed authentic scratch and regenerated 384-word stock image; missing/stale receipt, cancel and cold error suppress publication. | Entry at modeled clock 20; completion receipt modeled, no live initializer or execution. |
| `2019e2278855fbba44ed86d391d46e90eb892b4e` | Derived entry permits one digest-bound OPEN, 384 exact retirements, 99 memory events, 24 stores, exact selected dataset item and XOR/AES exit, four ACKs. | Prologue publication/drain/OPEN 14/16/20; bytecode fence/terminal 2,480/2,539 modeled clocks. Preloaded sealed backing only at this stage. |
| `11665aa1528e7035ddbcc4fee6db92119002e09a` | Live empty scratch → full fill → derived prologue → one stock iteration; no injected expected bank or preloaded scratch; 65,536 ACKs, exact 2 MiB dump, 384 retirements, 99 operations, 24 stores and four exit ACKs. | Fill report 417,806 clocks; OPEN-relative fence/terminal 2,485/2,544. Guarded exit 0/release. Host supplies authentic seed/compiler metadata; behavioral HBM. |
| `755e60f`, `78217ac`, `468d0805f76601c99f65235d4b493db47e4a15b6` | Original Yosys cast refused; cast successor reached TECHMAP but OOM at 2 GiB limit (peak 2,107,375,616 bytes, status 15), no final cells. Width-bounded S-box successor passes 512 substitutions, 512 round comparisons and 34 endpoint/cancel/stale rows; same guarded map succeeds. | Four-round shared ingress baseline: 23,072 LUT, 13,611 FF, 2,681 MUXF, 204 CARRY4, 526 INV; zero DSP and RAM. No watchdog on successful arm; release verified. |
| `e1f767ef664ca0e2652842c2579e0c0ab79c8561`, `8c24c9b` | Shared AES round overlaps writes; stock bytes, final state, offsets, tags and ACK parity. Matched xcup ingress map: **11,608 LUT (−49.69%), 5,950 FF (−56.29%), 2,583 MUXF, 204 CARRY4**, zero DSP/RAM. | Four/14 modeled clocks per hot/cold line after four-clock startup delta; hot terminal 70→74, crossing 84→88, cold tail/cancel 40→44. Same scope and passes; no fit or timing. |
| `be90f4c` + additive `88673cc92b29339e9e564334aef13ccf25bcaa27` | Full shared-round integrated replay exact 2 MiB, 65,536 writes/ACKs, one prologue and OPEN, 384 banks, 99 scratch operations, 24 stores, dataset and four exit ACKs. Original cross-run timing scorer exit 1 retained. | Both finish at 4,325,100,000 ps (10 ns fixture clock), absolute fence 432,449 and terminal 432,508; OPEN 429,964→429,968, relative terminal 2,544→2,540. No full-run latency improvement or attribution to execution datapath; stock scorer and additive readback pass. Guarded replay exit 0/release. |

**Provenance correction:** The earlier `f5d63b113bb55fe4a5c8c1f652e970d53c37c886` boundary test omitted Blake2b in the native harness and therefore used a zero seed. It demonstrates zero-seed transport parity only; archived-header provenance is withdrawn. The authentic crossing and full fill above supersede it. Initial log-name failure and seed-provenance rejection are retained.

**Independent host path (integration review `a57dce4059d591fb974a9044a866442a7f06b7b1`):** all 12 official light-mode raw full hashes matched (nine new, three prior); median light hash 168.11 ms, five cache seeds 1.542 s total. This is a correctness oracle, not a new sustained CPU mining rate. The captured chain contains 3,072 raw instructions, eight register files, seven Blake2b-512 transitions and final digest. All eight 5,772-byte SCP1 frames lower to 384 canonical descriptors each, no traps; CFROUND regression matches. Initial unlaunched lowering version superseded due to degenerate-op NOP normalization. Frames have one-iteration diagnostic limits; no full RTL chain run. Host-boundary estimate 49,152 payload bytes/hash before framing or latency assumes local scratch compression. Separate HashAes1Rx4 RTL finalizer matches all 64 output bytes against stock and independent Python on authentic 1 KiB initialization prefix, 12 clocks after final beat; incomplete/wrong-order/stale/cancel controls suppress publication. Guarded CPU terminal scratch capture matches eight stock boundaries and independent final Blake2b-256; full-length finalizer replay still staged. CPU terminal scratch is not FPGA-produced.

Evidence identifiers (SHA-256, retained privately): full initialized image `701b69af994e805999d68c845d1232c1d5c791f37bbe1583d7f7ef422addde85`; fill seal `d18e6f7d13624852b41a9f39730b7def7714d8e44ba49d2bf282e95f65b67ba4`; prologue `cad8edee836493aed1ccbeba4fa5ae1031cab11201db921e28aedb14ee319ca1`; derived execution `060a6848789ce799142eb263a13eb66b02c1b5f6e8bcbe13efabe3b58b0ad545`; live replay `cbcbf5020da8b7d84c4b2a4d6ccf85af49b518c1433a3802fd4fe62b4edf4fb0`; failed map `d24a847bbfa4edf91e8c3b1be579afa3741754a8d20f4f23e58ffc6a56b2322d`; successful baseline map `0cd807706bd3bb9f58fd22ddf2d761d84faebd97581da81bdc78db80229a2cbd`; shared-round RTL `a3e5fb6cc1cca7f4f3a269f8115484636260141671e3a97c6ad824d7d47ae5bf`; shared map `77ba6eb2766b5edc414ce960c06c5778938fe472b782f9a3bb832a49538d2b29`; full replay `dab30afc05f8365c75a7cddfd6f2b3110c2bab3a40c353e8e9aaf339771fda11`; CPU oracle `fdfcb0b01ec49cb01c06eaa30b987fd60871a59d8e268cbf9cb41c4f5f5b85ee`; host packet `bac3faa0aab560eea12808d0f9c652e12d12dab36c936c62f0095f6fba596d6f`; lowering `c7d6730900efd0a6ce85186fc048011f7165131908f5e93f2d877f9ccf7bb14c`; prefix finalizer `abb1c7ff3d1356628c7fe2fb90a3ad858da07bda433016260b7c40c6b1a74334`; terminal CPU scratch `091d396725a34dad3136f3c51bc752957d2174ab9ac5b4d1884dfe15a469ec77`; CPU final digest `4ba582089c6bc3611246afce4013e714e47eda08c6bfacccdceae9158a279305`; terminal capture seal `48fc0c8b505b0b3e4ca52ee254e280e83572e57528471a9199833f34832546bc`.

Host CPU model/OS and active/full wall durations not restated except where noted; no measured board/system watts, temperature, mining warm-up/scored interval, pool shares or proof outcomes in these scopes. No new physical device result, full FPGA hash, fitted timing, sustained H/s, energy efficiency or release. Historical graphic preserved.

## December 13 UTC — RandomX stock finalizer and dataset provisioning

Scope: CPU-host stock RandomX v2 (ZMR, rx/zecnero2) reference, bounded RTL simulation with behavioral peers, host fixtures and separate generic xcup component mapping. No physical FPGA or live pool operation. Source identifiers below are retained integration review commits; raw records remain private. Developer evidence and independent local readbacks reviewed, not independently rerun for this publication.

| Checkpoint / retained integration revision | Result | Timing, failures and limits |
| --- | --- | --- |
| `66c68bb900b73d630dfb650ab35cc7cc41a33d1a` | Full HashAes1Rx4 finalizer: 32,768 sequential 64-byte handshakes match terminal CPU scratch (2 MiB), one exact 64-byte stock-A output. Combining with 192-byte CPU stock register prefix reproduces official digest `4ba582089c6bc3611246afce4013e714e47eda08c6bfacccdceae9158a279305`. Alias, last-marker, incomplete-input, hold/cancel controls checked. | Output at fixture clock 163,863, guarded exit 0 and release verified. CPU produces terminal scratch and prefix; not an end-to-end FPGA hash. |
| `7f2129189a24f1507a4f18054a5d1815a968286b`, `81e74bce15cb739bcf27257012d80d35eb7fafe1`, `1dfe2af352f69e8dc2b7b7e4c4bccfa20cdbb955` | Hierarchy map and explicit GPR successor both exit 124 at 85 s payload limit, no final counts; peaks 623,300,608 and 564,670,464 bytes. GPR decoder rows 732→382; 507 exact stock rows. Static FP lanes and carried mode subsequently pass bounded lockstep/507 rows and map VM control/integer/divisor mask to 17,497 LUT, 4,654 FF, 3,429 MUXF, 568 CARRY4, 42 DSP48E2, no RAM. | No watchdog stop on timed-out maps; releases verified. Separate arithmetic and external memory not included. |
| `15470859178289d444f14d74b26d296e08806302`, `8718a5873ea947766ac45b15aa4cecccfd228bf2`, `e7b82f9098aba77dcb660ae4cdff042136065237` | Packed multiply: 1,415 LUT/616 FF/286 carry/78 MUXF/24 DSP; retained exact add/sub map 4,136 LUT/514 FF. Live radix-4 div/sqrt ring: 6,347 LUT/1,813 FF/555 carry/1,315 MUXF, no DSP/RAM. VM/control/arithmetic subtotal 29,395 LUT/7,597 FF/1,537 carry/7,034 MUXF/66 DSP. Ordered adapter 1,736 LUT/160 FF/78 carry/172 MUXF/4 RAM32M16; reconnected 507 rows incl. 384 banks and four ACKs. | All successful guarded maps released. One copy plus eight-channel octant and shared ingress: 65,166 LUT/30,786 FF/1,856 carry/10,392 MUXF/66 DSP/92 RAM32M16. Divisor counted once. Excludes ninth channel, physical hot/payload storage, shell, program intake and exit/finalization. No fitted utilization or timing. |
| `6967297dac6d328e485fc6976d554df37f3012f5`, `41dcbca837f38b0c4fea45efe80684919d59eda6`, `8901ea098fae93e12d5ddd2e5a7fd6220436340c` | Stock dataset 2,181,038,016 B + 21 cold owner slices of 1,835,008 B = 2,219,573,184 B, short 72,089,536 B on eight modeled 256 MiB windows. Overflow9 places 33,554,368 B tail and cold ranges in logical window 8; Paired16 max secondary 9,699,328 B. Five tests, 1,536+1,536 addresses, primary line. Native tail item 33,872,243 at 2,167,823,552 B, SHA-256 `fabbd8d8ce5e27c229075994722d6c3352c34c77cbc6407eac2ce178def27497`; logical router 8 operations/7 PC8 transactions/5 results. AXI3 slice 4 AR/7 R/1 AW/W/B/4 ordered publications; exact tail, masked STORE and drain controls. | Estimated cold-only 0.900–1.029 GB/s at modeled 132.16 H/s, not measured. No physical aperture, HBM or bridge qualification. |
| `200c156c16326837f19189b552bf356c5f5a0579`, `ef4ce354691182bdc1dcc104ac951680296eccd8`, `e7b82f9098aba77dcb660ae4cdff042136065237` | Seven logical provisioning tests, 2,080-range metadata, authentic sparse lines; readiness only for 512 B fixture. Seven durable SQLite tests incl. actual child exits and producer rollover; reopen verifies committed bytes. Two recovered generations, 3 AR/6 R/3 primary requests/3 exact publications, zero stale/revoked publication. | Reduced behavioral peers; external rollback fence, full stock image and physical persistence open. |
| `8a01ec279578e2be4a5fd2b212765843a2201f40`, `de38f0c029b51678e8b1d48583e142db73c568c6`, `a5a5310806b1f8303e9ff407a1a1be998fe52253` | Write path: 11 AW/W/B handshakes, four ACKs and two flushes; only complete 128 B reduced generation ready. Same backing handoff: four writes, two flushes, three AR/six R/two exact lines, revoke drains before next generation. Fresh SQLite reopen transfers authority for two 64 B plans after acknowledged writes/flush; preflush/stale/replay refused. | Guarded exits 0 and release verified. No physical persistence, transfer or external rollback protection. |
| `7cdb1c2eae70de372b6b81c3d269ce36069311d3`, `68028d330ce3de95a362cef34d8eef33940437f1`, `279050baad27abd65a4d595b51078bcdae3d9f0e`, `4cfb15c07d4eff74f0c6c3c7e36083f880c51577` | Streaming: 7 tests, three ranges/1,024 B via 576 B buffer (bound 1 MiB), full 2,080-range metadata uses placeholder digests. Batches: five tests + seven stream regressions, 33,280 B, 16 scopes, 520 ACKs; full geometry 532,480 scopes. Wide epoch crosses 65,535→65,536; rejects stale typed B despite matching low 16 bits/BID. Raw bridge 69 raw B, 68 attributed; foreign suppressed, genuine error drained, no ACK/flush; separate 64-ID exhaustion refuses further admission. | Epoch scorer exit 1 omitted stale CANCEL row; additive readback passes and rejects three mutations, original retained. Full provisioning requires 68,157,438 single-beat writes; endpoint completion/reset contract and safe BID reuse unresolved. Trusted manifest, full transfer/readback and physical readiness open. |
| `fc0c3baf956242018a0a08c79bd8db2489b8f57d`, `3949da9460db1528a8c9cfba3d4600c2c94f3ea4`, `de38f0c029b51678e8b1d48583e142db73c568c6`, `651f274ef172dc6b6f68b537224fcaddfcec846d` | All seven stock BLAKE2b-512 transitions from 256 B CPU banks exact, hold/stale/cancel pass. Modeled 2,048-commit controller passes, separate stock fixture initially compile exit 2 missing include. Corrected positive 1,152 retirements/three commits/7,675 clocks, no seed permit; strict trace exit 1 for two adjacent row swaps with unchanged payloads. Negative error/cancel arms each 1,152 retirements, two commits, no seed permit. | 196 modeled clocks/seed; negative arms 7,632/7,634 clocks. Additive trace readback and negative arms pass; not 2,048 actual RTL iterations. |
| `68028d330ce3de95a362cef34d8eef33940437f1`, `279050baad27abd65a4d595b51078bcdae3d9f0e`, `d1d814c71989bf77bf3516dd6daf5119a47ce692` | Diagnostic seed-bound 5,944 B successor bundle replaces 384 words; two reads, zero writes, rounding 2. Native witness first exit 1 (Cache/Dataset not set), no RTL. Corrected CPU light VM executes 2,048 program-0 iterations, captures two authentic 64-byte rows and rounding 2. Bounded RTL successor entry matches complete bank, two reads, zero writes, one invalidation. | 12,917 simulated clocks for authentic entry; no program-1 bytecode retirement. CPU predecessor, not autonomous full-program RTL. Exit 0/release on corrected run. |

Retained SHA-256 evidence identifiers: layout `09fcd6858909e030653e5d8bdbf9f9450a08cc3af8390a52840a2a82f40fcfdf`; VM timeout `bde131416f29fab0b488788e83119775af764c871e1930c612a1612f4aad2db1`; GPR timeout `d1ac25c1e1efcd7359999186fa7643ed2c1ee9bdd2927538a6ea495f63baaccc`; VM map `58892f37e3152fa240da679e36873ddfbb9dc03402b5de3d442e9dd99124af9d`; multiply `23f6dbae82acdb8287ad6bce0a82e22c6be4451c48058c78414f1e65767b77cd`; div/sqrt `28101f93b1c8b3bfd945cac16cbec291baeede9e372e916ceb27c32fcdcf115e`; adapter `268a79d02ed9dc398538f70f4ab27118cd84c8e742398a53f78560aec4a664da`; native tail/router `226e31d2e02b50e7b9bed5bdf6f4478b1a754ca725ad50c2db3b23bc9dff987a`; AXI slice `501c9eaf66b3198277a683fa353608ff2be21dc4b5d2a2ffd95e792700088430`; provisioning `e2bd829edf0138efd6b5b3109f938e893e0775ce98e5e81d319ad98d5883de56`; durable sink `7b657b471e7843bfbba67dfc86c229257516df292dfd9daf5c611021cdf5a9a9`; enrollment `959a90ee48d51633bca05156507fdedde0c3c6db6b1a88e015fc0665f4f4a1d1`; seed `fa0e664f1b16df4ac26b4363eedaa8dc8c0ec7a972e7831dfefe74e9ca01dd1d`; write `81f4052672c0e48f7e1c41c6581fd1a32b469fc7ea859acd4c6e3ae718e340b2`; custody `f6325668c26aeef42dcc6c5a3208409278c9714014517a8f24516ab1ec1e5571`; positive trace additive `a59639fea57efd3f2b202f6bb7e455b136d15e4291bfb1a448843ad49cdabdbc`; durable handoff `3529bec2efb5df80375f65fab15117a048473f4a39fb18271f0fff322b93c2ac`; negative arms `b5db46e804bba0938b90705d549209e9b0d6225526ed41c44e0dea53e6379e06`; stream `d121eca55a34bd594383f7b3a2e00d945408451333b931b0907209e4c8d985b6`; successor `c930187be096af7518a02b7eed6925abd366399ba76df798b0df5996e55716b0`; batch `ed2fb27b82951552254fee68d20b66187d14447d3a0f32971ab4ef610a4ebffb`; epoch `bc04b686e5cbd73380b0e3f06cfec2c0a69baa182bb6c5106ca914eca26e52a7`; native failure `e64169cd328d20255785def7f748b61f912380dfef26b61f098b24c54ff9dc22`; authentic successor `24f39767c302be5c1d55dfee9d0c1c372bd721cf32c16db0e841c7ff5a633ce8`; raw BID `2af2393ed634b894f784952bc7e3db45defa1dcf3208e0dbbe249f68bab0f149`.

Host model/OS and active/full wall times not restated except noted; simulated clocks are not device clocks. No measured power/temperature, mining warm-up/scored interval, shares or proofs; no new physical hardware benchmark. Historical graphic retained. 


## December 13 UTC — RandomX resident overlap and shared arithmetic

Retained engineering evidence reviewed December 13 UTC (20:25–21:22); scope is stock RandomX v2/ZMR CPU-host RTL, host fixtures and generic xcup mapping, not a new physical mining benchmark. Source revisions below identify the private engineering records; seals identify retained evidence without publishing raw logs or device/host identities. Resource release was recorded for completed guarded invocations; no hardware programming.

| Source revision | Measured checkpoint | Limits and failures |
|---|---|---|
| `c10493885eac063baa5b78da55129ad0797eb536`, `8da5f145780700393efbf426b0f97cec3de351cb` | Native CPU predecessor supplied authentic successor; program-1 bytecode 384 exact stock PC/banks, 78 first-touch rows, 82 ACKs incl. 19 stores, rounding 2, zero dataset claims at fence. First live epilogue matches native dataset XOR/AES, four tagged 32 B stores/ACKs, 76 other rows unchanged. | Behavioral peer; next-entry initially withheld for two missing witness rows. Historical fitted single low-address ingress archive separately confirms 69,635 writes and 69,635 reads with serialized BID 1 and drain; does not establish nine-window/reset/late-response safety. |
| `560ad090c098eb6e0a1fdf2590cc0825ee9e9f4e`, `b1ce7e80dd96649df7fce951ab777367f6ff78bc` | Read-only SQLite reconstructs 1,024 B and 33,280 B reduced plans incl. XOR fold; six tests (corrupt, partial, stale, alias, custody and receipt accounting). Five host aperture tests; one or nine logical ingress routes preserve global addresses. Conditional 132.16 H/s model demands 1.038–1.168 GB/s on single ingress or 0.901–1.031 GB/s concentrated on tail channel; historical low-block patterned run ~0.203 GB/s. | Model/archived data only, no physical high-aperture readiness. |
| `a2343fbe0f26208c5d25f5adeab7b0fdee25e41d`, `2750315e2330641b654891e8dd5f25b5c1c7b304` | Added two authentic prologue rows, verified 78 predecessor rows; two passes 768 retirements/164 scratch accesses/38 store ACKs, rounding 2→1. Autonomous successor session from one OPEN commits two epilogues, eight epilogue ACKs, 4,973 OPEN-to-terminal / 17,499 seed-to-terminal modeled clocks; zero production seed permits. | CPU predecessor/sparse witnesses; no full-length program. First aperture differential row failed exit 1 before AW/W; corrected decoder passed 67 vectors (42 accept/25 refuse), two tail writes, AW-before-W and foreign WID/BID error/drain. |
| `bafade763929965bf5032cc60c5e70b31b699694`, `a46cd671b6b6f1004738bdc6725954e2a4fca0dd`, `2f0703f9d725014eb7369ab29e335662df9afb8a`, `10c8219d35ec0047d5a7ce15c5efefd7de41c5c2` | Two-clock behavioral AXI00: two writes, three AR, seven R, one exact scoped publication; canceled and foreign replies drain. Fit handoff pins 542 HBM pins/32 active AXI pins and scoped 80-bit CDC constraints; Tcl mock and three sentinels verified. Three CDC schedules convert corrupted saved identity to SLVERR, zero runtime publications; ready loss drains accepted write. Disabled fit top manifest/seven module interfaces reproduced. | No actual build, retention of dormant constraints, routed CDC, high-aperture physical memory or reset/recovery proof. |
| `16076e4d13d23ed2aa09a2eccf5ef6dfa0d2ea9e`, `8bbc852d91099f52e72b1d218abec95311ad0d74`, `a52679cc932e1a6cd48eabd4950eb23156f107e3` | Matched two-context radix-4 ring: 4,873 serial→2,443 overlap clocks, 768 exact retirements, 40 returns at 28 clocks. Shared ordered context/eight AXI slices/six-cycle single-slot peer: 5,143→2,593 clocks, 768 retirements; each owner 63 hot reads, 17/18 hot stores, 2/1 cold stores, zero cold reads (corrected census). Authentic cold-read fixture: each normal arm 768 retirements, 198 scratch operations, 14 cold reads/3 cold writes; two-slot peer, 60 cycles: 6,102→3,302; 120 cycles: 7,122→4,022; five concurrent cold-read starts in each overlap arm. | Separate/private scratch in first comparison, shared modeled memory in successors; cancellation withholds canceled result and preserves peer fence/accepted write. 45.89%/43.53% lower modeled latency (1.848×/1.771× same-work throughput), not H/s or physical timing. |
| `4abc79bc630f3fd04d2459ccb4dbede933c20302`, `49eaae3945bb673c2b48399c6cd7996a1c5a7f0d`, `d3cdf295536083b7df0331376cebd733e25933d7` | Passive observer checks six exact 32 B reads and 24 sticky refusal controls; future preserving diagnostic budgets 21 fresh IDs. Scoped tail routed via global modeled AXI00, younger folded-primary reply held in order: three AR, six R, three typed returns, two exact publications; cancel drain and SLVERR no reopen. | Old command set cannot express high-address KAT; approved image pair, command, exclusive custody, full physical readback and reset/ID reuse remain open. |
| `49eaae3945bb673c2b48399c6cd7996a1c5a7f0d`, `788cdc2d5133191497d8eb67109d94fb36780d5d`, `3e9b04393c988f82a1dc1734b8c84d4558bf6414`, `e785988f327d56e746b7387af5de8f820d29b827` | Packed add/sub shared leaf: 768 retirements, 68 returns/owner, same 3,302 clocks as retained independent trace at 60-cycle memory setting; four contested edges/four input wait clocks; canceled return suppressed, peer all 68. Matched generic map 8,272→4,581 LUT (44.62%), 1,028→584 FF (43.19%), 256→128 CARRY4, 4,424→2,255 MUXF. | First independent arm exited 1 on wrong expected 38 operations/owner; final-row probe unreached. Corrected shared/cancel arms exit 0 using exact prior independent trace. Area only, no fit/timing. |
| `788cdc2d5133191497d8eb67109d94fb36780d5d`, `3e9b04393c988f82a1dc1734b8c84d4558bf6414`, `177796cd04f2f57c0c62b855d3b96c1fdb314284` | Two exact mapped 19-URAM288 banks pass vendor-model simultaneous/partial writes, isolation, held-result revocation and seven malformed accesses. Integrated alongside six behavioral siblings: 13 accepted, 11 retired, cancellation preserves accepted masked write. Dual narrow issue eight reads admitted in 8→7 inclusive clocks, both retire in 10; parked. | First compile exit 153 at 8 MiB VVP cap; compiler-only 24 MiB successor emits 21,843,019 B, simulation/postflight retain 8 MiB. No physical memory or dual-issue completion benefit. |
| `e785988f327d56e746b7387af5de8f820d29b827`, `a6e5dcca03808cef39483bd420ac7539a1720f0c`, `8b8746a02eb8b5cd54674f68df19f1192f109f9b` | Shared packed multiply: 768 retirements, 41 products/owner, cancellation parity, 3,302→3,362 clocks (+1.82% elapsed), three observed input wait clocks; same 17 AXI identities, 263→180 dual-slot clocks. Matched xcup map 2,830→1,863 LUT (34.17%), 1,232→686 FF (44.32%), 48→24 DSP (50%), 286 fewer carry cells/35 fewer wide muxes. Common unsigned 64×64 product with signed-high correction matches 1,706 stock trace records, 55 integer multiplies/owner, unchanged 3,362 clocks, 56 directed operations plus negative controls. | Packed multiply leaf LUT class mix differs after mapping; net actual counts used. Remaining cycle delta not fully attributed. Common integer product size savings not yet mapped; prior 42-DSP control map had three product origins. No whole-card area, clock or watts. |

Retained SHA-256 evidence seals (chronological, including failed invocations): `e1132efd2c6ebda30040dfcc495442091d404cdca8277529986a0b6396a991ad`; `db84a0694cdd294fdc00b0ed3a6c69416e3428d049d04c57cd6c57cd4d698384`; `d884ccec63657016a9e2594d4228ed8ff05de4647b613e82559edf7e5e8869a4`; `6d5b6f432044dd32c1ec68663494849873b6b516e17bd9c29ad32d78e57172d4`; `834f8a10a430fe4119304a4f8c9e17a50193dfd13d3b5ce233ece1764933b237`; `0f9d7049463dd771057c08da0b27caf2abbbc9cfd074abe2c7416e74707bb610`; `42d41cf4d1bfa76cacb07cdb93fac5062e065429e984d5fe7bb533b36a1ffa69`; `6d746e904f4ff218edbeca871729014f1bb24150c6c764b9309de4b3638d0ea8`; `0bd164568847ef415e049aa99b47a07c2e8205d442c3e3de8a4342872a3b6107`; `2ea23ac0dc43480a0547eaa3ae7d5637d17181ec4b7211e3eabcb6e4cc03dc3f`; `f4a480aca0e610727f9452d5f8866c3f26d89261915f412f01e95757903a895d`; `0b0543b73c2d6c4426b89cb9cddde25561b7c4d6f0f3e45d665e65ac05d4c916`; `97e39522f6cf276555d9711c1484b809ff5a723060c7310cb39152a3b0ac6342`; `29a2c796492b46b5ee3ab6f0f6fce68ac489aac1a314bb533664dce3f32d37d7`; `f60280e4711cfc20545b68996063a004761cb1966b2359ab463cc783cd7d3c15`; `8c1d9eb9bda08512bc21a2d5e99038ad556f03388d18bab828917d8247deabc0`; `a776b30d236cac6555bb45f5a2a619ecf3ffb6c6575cb78d2973f592330edf76`; `b295f52da529d3dd5900c10e1e9b3eea1b7e2a2464fa686a5b9b366fd40b1b97`; `27bcb6a71e8a96829e806c14d10e2e8a5ac289d79d4076c6b4cb146343fb6451`; `a0b217558677e85d6c78167f510f09a9b124529408c9b875ae96ca7dc0c8b8e9`; `49d0edb713d018d4829be37814d0b23dfa88d3dc01ccfdb64b49d86539fd23ef`; `83a885b89c01757af4981213c0e10954a47f2e928cc0b5fd5d2c5631acdf4b04`; `df4be26d78379843ae0a9dbc58d964c0f952a0571265cdece92a703331a7ba76`; `f34412bd150229a4b2850ddda56a50f09aab017a6cec6ca7b87d8539a955c742`; `268c9b0657918a3efc4bda96d4ff8a2c4f7541f0224c9503e6aee7dbe817fb45`; `32f4dcafdc01fdb71873fc18a1ad2fd71f58b7f64ada5c5d24abcb9c6b3b8513`; `838fa855e458601ec76db6b7074c6363ae1b43bba80be9ba4d18777281412fee`; `36a6350b3351cd570f0d86f687c6bdbf7a851522135faf7966c50e3d72ed5626`; `72313ff85468f9ed84a715482999d0433a6d3575ad5e18830f676c4213e4db12`.

Host model/OS, active/full elapsed wall (except explicitly stated), warm-up/scored mining interval, shares/proofs, measured watts and temperature not reported or not applicable. No new physical AMD/NVIDIA/Windows/CPU mining/distributed proving or FK33 result. Historical performance graphic and signed release unchanged.


## December 13 UTC — RandomX eight-bank context and shared keyed AES

All eight vendor-model hot scratch banks now pass at the actual ordered context boundary: 21 logical owners, 16 masked writes, 149 retirements, two cancellations, 152 logical URAM288 instances. Matched keyed AES sharing maps 14,844→9,658 LUTs (34.94% less) and 2,102→1,076 FFs (48.81% less), but pair latency rises 33→50 simulated clocks (+51.52%). Measured disjoint two-context inventory including steering and ordered payload is 155,198 LUTs with original integer paths or 158,934 with common products; one separately mapped image-intake path adds a distinct 4,123-LUT scope, not a simultaneous two-owner qualification. Common integer product control mapping trades 42→16 DSPs for 1,868 additional LUTs per VM. Stock high-tail epilogue and drain controls pass on the modeled shared AXI00 endpoint. These are CPU-host RTL and generic xcup component results, not a fitted card or measured mining performance. The released successful simulation/map invocations exited zero and the coordinator confirmed resource release. Prior failure and guard refusal retained. Source record revisions and evidence seals below identify developer-retained records, not independently rerun experiments.

| Source revision(s) | Observed result | Scope / limits |
| --- | --- | --- |
| `e3712fd041e48cc5034c33d0ee2638f6a77d21a3` | Common integer control map 42→16 DSP (61.90% fewer), +1,868 LUT, +2,315 MUXF, −216 carry, unchanged 4,654 FF per VM; same external fetch/divisor-mask counts. Two-owner compute subtotal 47,785 LUT/108 DSP original vs 51,521 LUT/56 DSP common. Stock iteration-1536 tail matches exact XOR/full bank and four ACKs before commit; canceled lower GPR write persists after drain, dataset SLVERR suppresses commit. FP exit controller map 4,535 LUT/2,676 FF/5 carry/34 MUXF. | No timing or complete fit; AES separately priced. |
| `45e56fab4a729486dfba5beb9b7230fa7d032ff0` | Keyed AES narrowed fixture matches 62 events (54 rounds), both outputs and 16-clock first result. Map 7,422 LUT/1,051 FF/5,077 MUXF/9 carry, zero DSP/RAM; combined FP exit 11,957 LUT/3,727 FF. Initial shared AXI00 fixture exit 1 on unexpected canceled-write response error; corrected R2 exit 0: four reads, eight beats, three writes, five publications/seven IDs. Canceled OKAY preserves bytes and reopens; canceled SLVERR drains, latches fault and suppresses publication. | Modeled endpoint, not physical HBM. |
| `fd333431e2c90998f7b62fe88757a62452cebad8`, `d057f956fae884e4a479262b63e8d638dd4461ed` | Dataset/GPR exit cut 5,751 LUT/4,892 FF/17 carry/63 MUXF; one exit subtotal 17,708 LUT/8,619 FF/31 carry/5,174 MUXF, zero DSP/RAM. Shared stock epilogue matches XOR/full bank and both scratch lines; four 32 B ACKs before commit. Error arm settles GPR then lower AES SLVERR fences upper write and second commit; combined 2 AR/4 R/7 AW-W-B/6 typed ACK/1 commit. | VM/context/physical transport excluded. |
| `72156cc08817fb17b8b92a0997fc679d2702d3f0`, `8229f4d4949ed3b0d6fbcdca74f2ba53e69a5ef8`, `5ab72f8b98ea0064d9cb60653a76aebab54c21be` | Continuation entry map 11,491 LUT/6,102 FF/186 carry/3,548 MUXF, four E-mask leaves, zero DSP/RAM. Two logical owners reuse authentic iteration-1536 witness: foreign cancel refused, old AW/W stall drains before new epoch, sole exact tagged GPR ACK, four fresh IDs, zero commits. Outer sequencer map 298 LUT/2,207 FF/20 carry/76 MUXF, zero DSP/RAM; one-copy exit+entry+session 29,497 LUT/16,928 FF. | Modeled 2,048-commit authorization is not full stock execution. |
| `cbcf48f91bb26eacdf5e8a96430a93228c7937bb`, `ddae3e28f9c33a497aef18f10fae507df0a6b6a4` | Matched owner-local pending queue: last input clock 41→6, first route unchanged at 24, final ACK 58→57; three exact writes and two typed ACKs both arms, canceled queued upper discarded. BLAKE2b seed leaf 12,662 LUT/4,266 FF/75 carry/8,200 MUXF zero DSP/RAM; seven exact transitions each 196 clocks. One-copy exit/entry/session/seed subtotal 42,159 LUT/21,194 FF. First preflight refused before service creation; same unconsumed receipt passed after pressure cleared at unchanged limits. | Queue parked; no meaningful endpoint completion gain. Mapping wall not reported. |
| `e1522e9cdcdb31d4f22d082c42a2c6ca72bd2a81`, `c28315caff32714af2a846673e3bcb1d943a3d8e`, `f03da0b350051cbab4579ff2d98e198b7350b1f2` | Independently regenerated inventory and two stock exit vectors; one-exit/session/seed sensitivity 114,107 LUT/108 DSP original vs 117,843 LUT/56 DSP common; two copies 156,266 vs 160,002 LUT. Two-private vs one-shared keyed AES with private store controllers: both full banks/four writes and ACKs exact, 33→50 pair clocks, 22-clock second-owner mixer wait, four held edges unchanged; revoke suppresses canceled stores/terminal and peer passes after six-clock wait. Matched xcup maps 14,844→9,658 LUT, 2,102→1,076 FF, 10,154→5,123 MUXF; net −5,186 LUT (34.94%), −1,026 FF (48.81%), −5,031 MUXF, +51.52% simulated pair elapsed; two-copy subtotal 151,080/154,816 LUT after substitution. | Single-copy session/seed cannot hold two live owners; subtotal not a whole-card map. |
| `c1660cb1669db20c7efc9ca2073a5ade0996506c`, `e3c551c2ad12208a8814286877787576093b7277` | Paired VM/context bridge 669 LUT/97 FF/4 RAM32M16; division/sqrt owner adapter 869 LUT/82 FF; subtotal 1,538 LUT/179 FF/26 carry/424 MUXF. Four ordered 512-bit lines + 21 detached 512-bit tickets = 12,800 bits, directed hold/write/priority/read pass; 2,580 LUT/2,048 FF/37 RAM32M16. Shared AES two-copy inventory now 155,198 or 158,934 LUT with 133 RAM32M16 in either row. | Disjoint component sums, parent control not counted twice; program/hot storage and physical transport excluded from these totals. |
| `c13a7abbee87d4f51fce006e857247c8be0199d2`, `0e454545cbf1e373198b2d2d46b822163b803cef` | One image-intake path maps 4,123 LUT/1,407 FF: two 384×117 arrays (89,856 bits) and selectors 1,062 LUT/351 RAM128X1S/102 RAM64M8; admission 1,589 LUT/813 FF; SHA leaf 1,472 LUT/594 FF/128 RAM32M16. Eight vendor-model hot scratch banks at actual ordered context boundary pass both endpoint rows for 21 owners, 16 masked writes, 149 retirements, two cancellations and held/superseded results. Eight verified 19-URAM288 maps instantiated logically (152 primitives); 87,951,255 B carrier, compile 4.55 s at 850,912 KiB RSS, simulate 8.36 s at 305,808 KiB RSS. | Intake excludes fetch register/VM, not simultaneous admission. Eight-bank logical topology only; stock bytecode+exit integrated vendor fixture, physical memory, placement/clock remain open. |

Retained evidence SHA-256 seals: `b5e2ab941527a8b9462f59e5ef5729a114541655344b99204c7ed800d4adcc33`; `7a0d8650d2f5c6e9f83d9bb60588f67eaee0d3492513f9ca2b806defa8104ac4`; `c9742074a881b869ae7a4d5ba753d3d99f01f823f4cd7ff17b9e249d100e052a`; `0ebde8a29f7fb9a71035c51aee294172f72b97850913c9170489acd349e8db17`; `eb3e42a1fb089189317180d9719e5d391f634bb461090542025d371b47a0b099`; `f67a63c53195411e996b8cc818b78445e7615cef88f59dad3fcd13e47d0a3f17`; `3d3c69b14017f2c1e3bbe1d28bded2fb5ced9b96b962329f5a404e55c68a73ec`; `0215850ce9f0edc0876e01735b220da0cbb57c6455c7a5e5c17bbe9580bfbd5c`; `19376d2de50d19e67acd801343c96b55f71c224abccdc8086488e231435eb49d`; `644ef974ff9e0d0d2dbc14b445bc7f7f419ddc64f2b35990905916747b54e7e1`; `02545544d5d5ed21b78069f58a54347a44fc170fa242c39753d91501036187f9`; `e46ae3ec70d52b9624d4412ca1393b0dd5802abb2051ff156941da30c2aba0f7`; `720a07183b64d5a70e301b60d66fb3f496a82c28fcace5473b87b0d3f8666bba`; `6224f83a943356829dba2f9d0ddbdda72c61df8a857bc40d31e46b180544faa7`; `7f00586414f42073fad909d8e00e24f2575d61a45fd5be7c15f7b8b37ec876ef`; `123055ca352da899d3660951ec227c2acaa5e2b29095435f223036bf7df569b5`; `bff10a39d628e05e21831718833f4522bc28dbe020985b00d7832aa0e36ca6dd`; `938bdd20e9cfb708815063d4dbe93dee4f3bf2db8ff3e59a2cdc8c6d935a9571`.

CPU host model/OS, active/full elapsed wall except reported compile/simulation stages, mining warm-up/scored interval, share/proof outcomes, watts and temperature are not restated or inapplicable. No new physical FK33, GPU, Windows, AMD, CPU mining or distributed proving qualification. No stronger comparable hardware result; historical graphic retained.

**Beta verification status:** The published sequence-2 signed beta verification index expired on December 13, 2026 at 11:23:57 UTC. The original assets and historical qualification remain unchanged; continued current release verification requires a separately authorized renewed signed index. Expiry alone does not establish installed software shutdown. The exact unsigned R6 successor remains technically tested only in its documented one-RTX-3080 Ubuntu 24.04 offline scope; technical/guide and separate source-rights decisions are still pending. R6 has no assigned index or sequence. Signing and publication are separate decisions. Source decision record `a73281c4ac32ae4c216526d10a37fd670ace962c`, unsigned archive SHA-256 `f5345b3a9ea1a4ccafea2534581aac4471bfc58bfe494b79ee81e64db285a1a8`, decision packet seal `53a00621a2a6a2f2bfd5ae1b92eaa8ef7925b258bb1cd78aa88f9318bbc5e1ae`. Historical distinct-Cargo-home and clean-user installation evidence remains passed; no new test, signing, release, or CUDA admission. CUDA/OCI follow-up parked. Public [verification notice](release-verification.md) and release asset metadata confirm the original index expiry and unchanged original index digest.


## December 13 UTC — RandomX continuous vendor-bank execution and paired exits

CPU-host RTL (Icarus/VVP) with eight vendor-modeled hot scratch banks (152 logical URAM288 instances), modeled cold memory, stock CPU-derived witnesses. Two logical contexts are not two physical devices. No FK33 programmed or mined. Retained engineering source revisions and evidence seals below; raw logs remain private. Successful invocations exited 0 and resource release was independently recorded; failed invocations and limits retained.

| Source revision | Result and scope |
|---|---|
| `5f44e06990794249a4576331759c079e81966bc0` | Full eight-bank stock fixture compiled in 4.73 s (863,324 KiB RSS, 89,050,522-byte VVP); 20 s simulation cap at image attempt 2, accepted byte 880; exit 124, no stock bytecode or exit verdict. |
| `df5139c32e11d2570fe519ce460aa1a68366c98f` | Post-authentication LOAD seam, zero byte ingress: 384 exact descriptor writes, 161 stock full-bank retirements, 41 memory events and 39 hot commands before unchanged 20 s cap; exit 124, zero exit ACKs. Compile 5.97 s, 863,456 KiB RSS, 89,053,140-byte VVP. |
| `d0b2b53612bb3f8d70662e6d16133aa8d960d666` | Same retained VVP, no rebuild, 50 s cap: pass in 31.27 s, 309,832 KiB RSS; exact 839 retained prefix events, 384 retirements, 89 hot rows, 94 hot commands, four exit ACKs (two hot/two modeled cold writes). Fence 2,486 and terminal 2,545 clocks, each +6 versus behavioral reference. Offline-authenticated image; zero byte ingress. |
| `6e4eb68f22c7abc1ae89928f0f84880bb63f4054` | Rehydrated first-exit stock state, both cold 64-byte reads and complete 2,050-bit next-entry bank exact in 18 simulated clocks; three hot residue lines checked separately; zero architected hot prologue reads, zero second bytecode execution. |
| `3f2403068b4faad1b7e30d0943feddd9942d01ea` | Second-iteration fixture sealed 384 descriptors in 385 clocks, exit 1 at first stale-start assertion before any second retirements. Stimulus presented the live tuple after report ACK; separate stale/wrong-owner checks unreached. |
| `256e45227d7545a0e516a81be55fc4e242c673d5` | Fixture-only wrong-limit/stale/wrong-owner correction passed. Second stock iteration from rehydrated authentic carry: 384 retirements, 99 memory events, 90 hot commands, 83 audited rows, item 5,355,351 and four cold exit ACKs. Fence 2,484, terminal 2,558 clocks; VVP 31.36 s, 309,616 KiB RSS. Not uninterrupted custody. |
| `03116de72a65c3cf6061dc062bd2c2835d460564` | Two uninterrupted stock iterations, one authenticated image and one host OPEN, same eight vendor hot banks and modeled cold backing, no host reseed. 768 retirements, 198 scratch events, 184 hot commands, 155 audited rows, both dataset items, eight exact exit ACKs. Both bytecode fences 2,486 clocks; exits 2,538 and 2,554 clocks. VVP 55.39 s, 310,096 KiB RSS. |
| `5793ef866d08ae51987f43a4da21cabbfb38725c` | Two resident stock contexts, eight vendor hot banks, retained two-slot 60-cycle cold peer and explicit-cancel ring: 768 retirements, 181 hot commands over 167 audited rows, 14 cold reads, three cold writes, 15 contested ring edges, five overlapped cold-read starts. 3,302 clocks identical to behavioral reference; VVP 41.26 s, 309,472 KiB RSS. Both lanes stop at bytecode fences. |
| `e4b222ba6893e630cca16e17a6aa1c54d744b840` | Paired exit fixture Icarus elaboration failed on duplicate offset declaration; exit 1 before simulation/scoring. |
| `2595dd25bb0a53fa1b596618c7c49aec80afaa6f` | R2 identifier-only correction compiled; Icarus VPI refused multidimensional fscanf destinations; exit 1 before experiment/scoring. |
| `fbea3a9123b890141642bcd63f0ee3feffbe5ba6` | R3 scalar parse/indexed assignment only: two sealed PC384 banks, two private controllers and shared keyed AES pass stock items 5,355,351/24,062,309, six cold/two hot stores, eight ACKs, both committed banks and PC227/AES alias. 347 clocks, 14 AES wait edges, 169 dual cold-slot edges; VVP 6.73 s, 307,796 KiB RSS. Exit-only fixture. |
| `95c85419868162aed5e9313e3ad2a15bbc103e7a` | Integrated paired actual VM fence-to-exit on persistent modeled memory, no scratch restore: 768 retirements at 3,302-cycle bytecode boundary, both exact dataset/GPR/AES epilogues, eight typed ACKs, six cold/two hot writes, 169 vendor-hot/26 modeled-cold owner rows audited. Exit stage 347 clocks, 14 AES wait edges; VVP 47.57 s, 310,948 KiB RSS. |
| `a84aa328e691f67be19b6d3fccf5872bb21904d9` | Missing second-lane continuation witness: independent replay confirms two cold source rows untouched by retained stores; bounded stock CPU helper matches all 2,050 bits of independently derived next bank. Other lane witness already retained. No VM/bytecode/epilogue rerun; actual contested paired RTL continuation remains open. |

Evidence SHA-256 seals, in row order: `515c85a603f038d1cdcf4ef2db06b80f89448238caa5bb931c75770e0e106fc0`; `9f59fa02184f5f65098bc47987a37e3770b8e27286825ee319e7cf112050cc95`; `fd84d1f155f6de34dc9561749c69af96ada3c37fba5c3ad116ef515e459d0fb3`; `4d21ee641cdead7757bc5788f444d7aa7e85ab973283194ac5c49d278b361c86`; `b1807b5fc848ebc250e81f1af5b3f0ca31e34b87c35282da210ec78173e067d2`; `da25830f0c7116668415c89b962949d385c221b16a842bb8318291bd945ba001`; `5c950629598cab24c71f6fbd0b4be97ddb178cccf3d55e643bcb998fbc48c600`; `77413de5e5fc4b05b35dccbd9e7815a77c1f83da45099b8a00dcee4f452e66db`; `06ac6fe146c248de7a84a831a237d23c826bed684cbaf84f0e2af4d7db1602b8`; `632447252a55aa49623cb54556fcc04ea714081c6352887fb89b42ec616e9aec`; `b7aebc570eb35fee9c481425175b663bb1b44d7d703446d7621ff761d5c820cc`; `2ce5e2d82955db3306f2f31a7a4113ddebf97bc7c95ae967e57544b0ebde6484`; `3b7607c776cbb0cad7279b400c5afdf14f9970e338203e8b078bf4860b526b99`.

Host model/OS and full end-to-end elapsed (outside reported compiler/simulator stages) are not restated in these records. Mining warm-up/scored duration, shares, proof counts, power and temperature are inapplicable/not measured. Full autonomous 2,048-iteration stock program, complete eight-program hash, paired next-entry execution, physical HBM/CDC and ID reuse, whole-card fit, routed timing and separately admitted ES1 hardware canary remain open. No new physical FPGA, CPU mining, GPU, AMD, Windows, PRL or distributed proving performance; no replacement performance graphic.
