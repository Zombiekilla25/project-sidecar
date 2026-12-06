# Resident CPU prover on one RTX 3080 system

On an i9-9900K with a four-thread CPU allocation, keeping the stock producer alive changed verified certificate throughput from **1.052 to 1.215 certificates/min**. Both runs used the same RTX 3080, job, official witness predicate and independent verifier. Each run admitted cycles for 30 minutes and drained the last cycle.

| Measured quantity | Fresh producer | Resident producer |
|---|---:|---:|
| Search attempts | 7,000 | 8,000 |
| Full wall including drain (s) | 1824.56 | 1827.48 |
| Productive search window (s) | 26.43 | 30.76 |
| Attempts/s during search | 264.81 | 260.07 |
| Attempts/s over full wall | 3.837 | 4.378 |
| Independently verified by cutoff / after drain | 31 / 32 | 36 / 37 |
| Corrupted proofs rejected | 32 | 37 |
| Mean GPU board W / sampled peak GPU °C | 12.48 / 39 | 12.86 / 39 |
| CPU time (s) / cgroup peak GiB | 6477.0 / 8.12 | 6631.7 / 8.02 |
| Peak CPU package °C | 73 | 71 |

## Same-witness comparison

The two runs shared 35 complete cycles (7,000 search attempts), with byte-matching selected witnesses in all 32 winning cycles. Median paired savings were **7.64 seconds** in the complete proof phase. Setup and proving together accounted for 7.51 seconds of median paired savings. Each certificate still went to a separate verifier process that also checked a corrupted copy.

![Paired proof-phase duration in seconds for the same emitted witnesses](../../assets/native-fp8-matched-proof.png)

The experimental harness reused the producer’s in-process prover setup. The allocation remained four CPU equivalents, 14 GiB cgroup memory, zero cgroup swap and 128 tasks. GPU board telemetry covered 1826.40 s (1,748 samples); whole-system watts were unavailable. At most one certificate was constructed per winning cycle. These two sequential observations support an offline comparison on this configuration. Pool submissions were zero, and pool acceptance, staleness, effective H/s and distributed speedup were unmeasured. The published Linux release keeps its original workflow.

[Resident measurements](data/2026-12-06-native-resident-summary.json) · [Per-cycle CSV](data/2026-12-06-native-resident-cycles.csv) · [Paired data](data/2026-12-06-native-resident-pairs.csv) · [Earlier cold window](2026-12-06-native-linked-fp8.md)
