# Four- and six-thread stock proof comparison

Three distinct retained private Testnet2 winners were replayed offline with the same dense stock worker, witnesses, headers and targets. Each allocation used one prover, a 14 GiB memory cap and zero cgroup swap. Each fresh verifier process checked a new certificate and a corrupted variant. All three positive and three negative controls passed at each thread count.

| Measurement | 4 threads | 6 threads |
|---|---:|---:|
| Cold proof, including setup (s) | 48.92 | 35.36 |
| Resident proofs (s) | 38.62, 39.03 | 28.29, 28.83 |
| Three proofs through independent verification (s) | 154.80 | 116.02 |
| Verified proofs/min over that interval | 1.163 | 1.551 |
| Unit CPU time (s) | 575.11 | 614.11 |
| Peak cgroup memory (GiB) | 8.05 | 8.16 |
| Peak package temperature (°C) | 71 | 73 |

Six threads improved verified throughput by 33.4% over these three matched cases. The run included a cold start and separate verification processes. Each of the three six-thread verifications took 7.39–7.48 seconds. Testnet2 peer credit needs its own live comparison.

### Where the proof time went

Separate traces timed calls in the unchanged stock binary. These are median wall seconds across the same three witnesses. The instrumented runs also produced independently verified certificates. The first four-thread trace stopped during the handoff to verification. A subsequent verifier-only run checked the three preserved certificates.

| Proof phase | 4 threads | 6 threads |
|---|---:|---:|
| FP8 system proving | 16.959 | 12.434 |
| Recursive Poseidon proof | 17.149 | 12.628 |
| Outer recursive BLAKE3 proof | 5.036 | 3.748 |

Within six-thread FP8 system proving, the batch STARK took 12.269 s. Its trace and auxiliary commitments took 4.081 s and 4.525 s respectively. Across those commitments, low-degree extension and tree construction took 8.256 s. Two of three timed batch-Merkle calls were inside this interval (median combined 1.196 s). The third call occurred outside (median 0.608 s). The 1.792 s figure covers all three calls. The grouped inverse FFT took 0.320 s. Adding nested timings would count work twice. These measurements bound how much of a stock proof an accelerator for one such routine could affect before transfer costs.

Comparison manifest SHA-256 is `6c36e7b841edf4c04d90a2ce6472ccca1105a5a051d14c4fe88e0b6c128dbdfd`.

### Smaller allocator footprint

On the same three cases with six threads, limiting glibc to two arenas reduced peak cgroup memory by 77.6 MiB, from 8.16 to 8.09 GiB. Complete verified throughput was 1.513 proofs/min compared with 1.551 using the default allocator. All three fresh proofs passed and all three corrupted variants were refused. Two resident workers at the observed memory footprint would still exceed 14 GiB. The default allocator remains the candidate for the serial live comparison. Allocator trial manifest SHA-256 is `9a22de4cd8b9b3dc3c993388610d380be93a80d1d30e750d9a55e1adde44e3f3`.
