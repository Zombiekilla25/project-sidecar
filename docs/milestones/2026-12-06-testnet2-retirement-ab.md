# RTX 3080 private Testnet2 retirement comparison, 6 December 2026

One serial A/B on one RTX 3080 and Core i9-9900K. Each arm used four Rayon threads, a four-CPU quota, 14 GiB of memory, zero cgroup swap, a 128-task limit and the same restored 340 W board cap. Each warmed up for 300 s and admitted scored search launches for 1,800 s. Drain is charged through completion.

| Scored metric | A · hard cancel | B · bounded discard |
|---|---:|---:|
| Full wall including drain (s) | 1,800.03 | 1,819.58 |
| Completed eligible tickets | 196 | 185 |
| Eligible work units | 51,380,224 | 48,496,640 |
| Full-wall eligible FP8 H/s | 28,544.10 | 26,652.70 |
| Target-weighted accepted work units | 36,700,195.00 | 36,700,195.00 |
| Target-weighted accepted work/s | 20,388.67 | 20,169.63 |
| Scored proofs retired before submission | 15 | 16 |
| Unresolved sends, full run | 0 | 0 |
| Uncredited new durable receipt rows, full run | 0 | 0 |
| Time inside search calls (s) | 17.43 | 17.13 |
| Mean GPU board power (W) | 13.42 | 14.13 |
| Board observation span (s) | 1,800.03 | 1,819.58 |
| Median board sample period (s) | 1.12 | 1.12 |
| Maximum board sample gap (s) | 1.21 | 1.18 |
| Peak scored GPU temperature (°C) | 40.00 | 40.00 |
| Peak scored CPU temperature (°C) | 75.00 | 73.00 |
| Scored cgroup CPU time (s) | 6,831.69 | 6,906.51 |
| Acknowledged accepted / rejected / stale / unknown | 35 / 1 / 0 / 0 | 35 / 0 / 0 / 0 |
| Submitted proof time, median (s) | 38.668 | 38.243 |
| Submitted proof time, sum (s) | 1474.701 | 1438.426 |
| Submit / response time, sum (s) | 2.430 | 2.585 |
| Retirement-triggered worker restarts | 15 | 15 |
| Retirement-triggered restart time, sum (s) | 4.022 | 4.059 |
| Late grace attempts | 0 | 1 |
| Late grace wait, sum (s) | 0 | 0.407 |
| Workers retained after normal completion within grace | 0 | 1 |
| Proof timeout restarts, full run | 0 | 0 |

B relative to A: -6.63% full-wall eligible work/s and -1.07% target-weighted accepted work/s. Both arms used the same native proof module, policy audit and independent private peer. Submission targets and original search cohorts were joined against the durable peer ledger. Different live job arrivals and share luck limit causal attribution from one sequential comparison.

Each eligible private Testnet2 ticket represents one 16×16×1024 tile. The upstream vLLM launch selector refuses this 16-column shape on its Hopper and Blackwell profiles. The reported H/s uses Sidecar’s private ticket geometry. [Upstream geometry cross-check](https://github.com/Zombiekilla25/project-sidecar/pull/70).

Worker restart time measures retire-triggered stop/start calls. Timeout-triggered restart duration is unavailable; lazy prover setup is charged to the following proof. Retired output never enters submission. A pool reject classified as stale is still a rejected acknowledgment. The separate stale-ack column counts client stale outcomes. Board power is GPU-only. Means are withheld when the observation span covers less than 99% of elapsed time or a gap exceeds five seconds or three median sample periods.

A cohort: 2026-12-06T18:10:48.766588+00:00 to 2026-12-06T18:40:48.795862+00:00. B cohort: 2026-12-06T18:46:04.933092+00:00 to 2026-12-06T19:16:24.509916+00:00.

Retirement-client SHA-256 `8ad6072066c21e6aa35a76d104db31c1016db84b2540ec9a03f8ebb0435d2420`. Stock native prover SHA-256 `4b80ba1e09fdf319210608c3866ef283cbd6c1fa6915d60d93cf4160529c33bc`.

Verified private evidence manifests: A `dca0bcfceb2845a179b2a95f9207d9a8b17d3210f13994892b9707ed279eb4b7`; B `2b7b20bab27bd8cf834720f0030c3fcff779c01823d99819905831c85a911043`. Both owned units exited 0, the cgroups disappeared, the temporary forwards closed and GPU locks/compute roster were clear at release.

**Disposition.** Keep hard cancellation as the default. This candidate did not improve both primary live metrics in the controlled pair.
