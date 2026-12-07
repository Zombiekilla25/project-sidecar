# Hardware benchmark ledger

Rates carry their own units and timing windows. Blank power and share fields mean the instrument did not provide that measurement. Source digests, settings, work counts and timing denominators are in [measurements.json](measurements.json).

| Hardware | Workload | Outcome | Wall (s) | Measured rate | Mean board W | Peak observed °C |
|---|---|---|---:|---|---:|---:|
| RTX 3070 8 GiB | offline arithmetic | pass | 3.99 | Full reload 51,565.144 fixture eval/s · Persistent compact 64,777.595 fixture eval/s | — | 38.00 |
| RTX 3060 12 GiB | offline arithmetic | pass | 4.99 | Full reload 5,234.468 fixture eval/s · Persistent compact 10,623.911 fixture eval/s | — | 35.00 |
| RTX 3080 10 GiB + Core i9-9900K | offline FP8, fresh producer | pass | 1,824.56 | Search-phase 264.812 attempts/s · Full-wall 3.837 attempts/s · Verified 1.052 cert/min | 12.48 | 39.00 |
| RTX 3080 10 GiB | mainnet PRL, incomplete warm-up | partial | 142.05 | Median miner display 121.665 TH/s | 274.59 | 74.00 |
| Core i7-7700K | off-host CPU proof | stopped | — | — | — | 81.00 |
| Intel N100 | off-host verification of retained certificate | stopped | — | — | — | 70.00 |
| RTX 3080 10 GiB + Core i9-9900K | offline FP8, resident producer | pass | 1,827.48 | Search-phase 260.070 attempts/s · Full-wall 4.378 attempts/s · Verified 1.215 cert/min | 12.86 | 39.00 |
| RTX 3080 10 GiB | Current PRL mainnet, 220 W | pass | 1,800.00 | Miner time-weighted 108.997 TH/s | 209.66 | 69.00 |
| RTX 3080 10 GiB | Pearl V4 FP8, private Testnet2 | pass | 1,815.49 | Full-wall eligible-ticket work 21,081.402 FP8 H/s · Private-pool difficulty-equivalent estimate 21,370.208 FP8 work units/s | 13.88 | 40.00 |
| Core i9-9900K | offline CPU proof, same Testnet2 witness | pass | 106.93 | — | — | 72.00 |
| RTX 3070 8 GiB | Private FP8 Testnet2, single Jammy search card | pass | 664.57 | Target-weighted independently accepted 17,356.054 work units/s | 27.54 | 38.00 |
| RTX 3060 12 GiB | Private FP8 Testnet2 first-share canary | partial | — | — | — | 42.00 |
| RTX 3060 12 GiB | Current PRL mainnet, incomplete 30-minute interval | partial | 689.50 | Post-warmup miner display, time-weighted 55.100 TH/s | 159.55 | 73.00 |
| RTX 3080 10 GiB + Core i9-9900K | Private FP8 Testnet2, immediate cancellation | pass | 1,800.03 | Completed eligible work 28,544.105 FP8 H/s · Target-weighted independently accepted 20,388.666 work units/s | 13.42 | 40.00 |
| RTX 3080 10 GiB + Core i9-9900K | Private FP8 Testnet2, bounded discard | pass | 1,819.58 | Completed eligible work 26,652.703 FP8 H/s · Target-weighted independently accepted 20,169.632 work units/s | 14.13 | 40.00 |
| RTX 3070 8 GiB | Current PRL mainnet, incomplete 30-minute interval | partial | 689.01 | Post-warmup miner display, time-weighted 66.800 TH/s | 79.86 | 52.00 |
| RTX 3060 12 GiB + two RTX 3070 8 GiB | Private FP8 Testnet2, shared-prover three-card run | pass | 667.60 | Aggregate target-weighted independently accepted 16,491.893 work units/s | — | 39.00 |
| RTX 3060 Ti 8 GiB | Current PRL mainnet, 30-minute scored interval | pass | 2,157.66 | Post-warmup miner display, time-weighted 72.518 TH/s | 183.69 | 70.00 |
| RTX 3080 10 GiB | Offline RegressionNet continuous search | pass | 300.06 | Completed search attempts 354.911 attempts/s | 92.42 | 63.00 |
| RTX 3060 12 GiB | Historical private Testnet2 one-share canary, carrier round trip | pass | 30.07 | Private peer credited expected work / carrier round trip (one share) 17,434.582 expected work units/s | 35.80 | 42.00 |
| RTX 3060 8 GiB | Current PRL mainnet, 30-minute scored interval | pass | 2,157.71 | Post-warmup miner display, time-weighted 54.437 TH/s | 145.84 | 61.00 |
| RTX 3060 12 GiB | Current PRL mainnet, 30-minute scored interval | pass | 2,157.71 | Post-warmup miner display, time-weighted 55.235 TH/s | 156.25 | 72.00 |
| RTX 3070 8 GiB | Current PRL mainnet, 30-minute scored interval | pass | 2,157.33 | Post-warmup miner display, time-weighted 66.746 TH/s | 80.17 | 52.00 |
| RTX 3060 12 GiB | Private Testnet2 V4, one-job remote GPU search canary | partial | 25.54 | Single-canary peer-credited expected work 0.000 expected work units/s | — | 33.00 |
| RTX 3060 8 GiB | Private Testnet2 V4, one-job remote GPU search canary | partial | 12.84 | Single-canary peer-credited expected work 0.000 expected work units/s | — | 32.00 |
| RTX 3060 Ti 8 GiB | Private Testnet2 V4, one-job remote GPU search canary | pass | 49.91 | Single-canary peer-credited expected work 21,010.005 expected work units/s | — | 30.00 |
| RTX 3080 10 GiB | Private Testnet2 V4, serial control | pass | 1,822.38 | Eligible normalized work 21,864.693 work units/s · Independently credited expected work 20,138.552 expected work units/s | 13.98 | 40.00 |
| RTX 3080 10 GiB | Private Testnet2 V4, one-candidate GPU lookahead | pass | 1,850.69 | Eligible normalized work 41,360.789 work units/s · Independently credited expected work 18,130.774 expected work units/s | 14.00 | 41.00 |
| Core i9-9900K | offline dense FP8 proof and verification | pass | 154.80 | Independently verified 1.163 proofs/min | — | 71.00 |
| Core i9-9900K | offline dense FP8 proof and verification | pass | 116.02 | Independently verified 1.551 proofs/min | — | 73.00 |
| RTX 3060 12 GiB + Core i9-9900K | private Testnet2, multi-job rollover canary | partial | 217.85 | Independently credited over canary 24,066.067 expected work units/s | — | 34.00 |
| RTX 3080 10 GiB / Core i9-9900K | Private Testnet2 V4, serial six-thread proof | pass | 1,801.92 | Eligible normalized work 35,933.741 work units/s · Independently credited expected work 28,514.251 expected work units/s | 14.78 | 41.00 |

## Current PRL share and sampling coverage

These are customer-work acknowledgments reported by SRBMiner. An em dash means that an exact count could not be established. The coverage columns give the observed time used for the rate and board-power averages after warm-up.

| GPU | Backend | Rate coverage (s) | Board coverage (s) | Accepted | Rejected | Stale |
|---|---|---:|---:|---:|---:|---:|
| RTX 3080 10 GiB | SRBMiner-MULTI 3.9.3 | 1,790.19 | 1,799.24 | 17 | 0 | 0 |
| RTX 3060 12 GiB | SRBMiner-MULTI 3.9.0 | 270.31 | 389.28 | 2 | — | — |
| RTX 3070 8 GiB | SRBMiner-MULTI 3.9.0 | 270.06 | 388.62 | 6 observed, boundary delta unknown | — | — |
| RTX 3060 Ti 8 GiB | SRBMiner-MULTI 3.9.3 | 1,780.51 | 1,798.91 | 20 | — | — |
| RTX 3060 8 GiB | SRBMiner-MULTI 3.9.3 | 1,780.61 | 1,798.55 | 9 | — | — |
| RTX 3060 12 GiB | SRBMiner-MULTI 3.9.3 | 1,740.61 | 1,798.76 | 7 | — | — |
| RTX 3070 8 GiB | SRBMiner-MULTI 3.9.3 | 1,770.54 | 1,799.21 | 13 | — | — |

## Interpretation

See the dated [hardware inventory](inventory.md) for device counts, operating systems and pending qualification conditions.

* Arithmetic fixture rates use timed blocks. Each card ran two orders of six batch sizes and six policies. Temperature is the highest captured value; the short arithmetic runs sampled too sparsely for sustained power or efficiency.
* For native FP8, full-wall time includes search, proving, independent verification and drain. The verifier also had to reject a corrupted proof. The external current-PRL miner reports its own algorithm and units.
* A partial run may have valid rate samples before a guard stops it. Its row gives the measured interval. A full-window rate requires a complete scored window.

## Repeat runs

There is one qualified run per exact hardware, backend and settings combination. Cross-model pooling would conceal the different devices or workloads.
