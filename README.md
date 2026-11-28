<p align="center">
  <img src="assets/project-sidecar-logo.png" alt="Project Sidecar" width="512">
</p>

# Project Sidecar

**GPU and FPGA compute research for Pearl (PRL) and Quantus (QTC).**

Sidecar tests whether specialized GPU or FPGA computation can help with real workloads. We publish results with their source, test and hardware limits so that simulation, local verification and public mining are not confused.

> **Experimental project:** There is no supported public FP8 miner release or downloadable binary. Internal packages are inactive, redistribution of native binaries is not cleared, and local tests are not public network shares.

## Latest verified status — November 28, 2026

| Workstream | Verified result | Still open |
| --- | --- | --- |
| **PRL FP8 / RTX 3080** | An exact dual-RTX 3080 R1 fixture measured the x86-64-v3 prover at **0.04149 certificates/s** versus **0.03717** for stock (**+11.60%**, six matched pairs; 144 verified certificates and 132 durable local acknowledgments). | Local fixture only; this is not public pool acceptance or a general hashrate claim. |
| **Search performance** | A separate 20-pair legacy search benchmark measured **816.60 attempts/s** at 2,400-attempt shards versus **790.33** at 1,200 (**+3.32%**). | Legacy fixture CLI only. The shard size is not qualified for the authenticated ABI-v2 worker. |
| **Internal RC9 package** | Clean extraction passed **67/67 offline tests** and verified **20,516 source files**. RGB CPU capability detection selected the pinned x86-64-v3 proof child; a negative fixture selected stock fallback. | Startup stays disabled: the generated stock bootstrap symlink is rejected by the source verifier. RC9 has not been GPU-tested. |
| **Quantus QPoW / FK33** | The pinned scalar candidate passed official-oracle comparisons and an AMD vendor-TAP simulation: all **8 expected response frames** matched across eight commands. | No FK33 silicon mining or physical hashrate. ES1 toolchain, bitstream compatibility, board timing/CDC and canary/rollback gates remain open. |
| **FK33 co-processing** | Pearl and Quantus RTL, transport and implementation experiments are preserved with source-specific reports. | No currently published complete board image is qualified for mining; physical bridge, board timing and silicon compatibility remain separate gates. |

The RTX 3080 numbers come from different bounded workloads and source revisions. They do not establish profitability, public Testnet2 acceptance, or qualification of the RC9 distribution. Quantus vendor-TAP results are simulation evidence, not physical FPGA results. See the [dated milestone report](docs/milestones/2026-11-28-release-and-quantus.md) for methods and boundaries.

## Hardware and compatibility

| Hardware | Current status |
| --- | --- |
| RTX 3080 | Real CUDA work has passed on specific earlier source-pinned builds. RC9 itself has CPU-only package/runtime evidence and remains GPU-unqualified. |
| RTX 3060 / 3060 Ti / 3070 / 3090 | Not runtime-qualified for this miner. |
| SQRL FK33 / VU33P | RTL and routed-design results exist for specific candidates; no fleet-ready PRL or Quantus mining image is qualified. FK0957 ES1 compatibility is unresolved. |

Compile compatibility does not equal hardware qualification. A tested GPU or FPGA result applies only to its exact source, executable, configuration and workload.

## Installation readiness

There is **no supported public installation procedure** today. Ubuntu checks are development/preflight checks only; HiveOS and RabidOS installation and recovery are unverified. Do not install an internal build over another miner, enable a service, change pool or payout settings, or copy CUDA libraries from another system.

Use placeholder credentials in examples. Never put a real wallet or password in a URL, shell history, log or GitHub issue.

## Roadmap

1. Repair RC9's generated-runtime inventory rule without weakening source integrity, then qualify the exact packaged runtime.
2. Verify public Testnet2 job, submission and accepted-share behavior before making network mining claims.
3. Complete dependency notices, SBOM and written native-binary redistribution rights before publishing binaries.
4. Qualify RTX models individually and document supported driver/runtime combinations.
5. Close FK33 board clock, CDC, silicon-revision, compatible-image and rollback requirements before any canary.
6. Publish short, source-pinned milestone updates when evidence changes; retain detailed experiments in dated reports.

## Development and evidence

- [Latest PRL FP8 and Quantus milestone](docs/milestones/2026-11-28-release-and-quantus.md)
- [Public status update workflow](docs/public-status-update-workflow.md)
- [Project progress and open gates](https://github.com/Zombiekilla25/project-sidecar/issues/3)
- [Quantus QPoW / FK33 workstream](https://github.com/Zombiekilla25/project-sidecar/issues/4)
- [Documentation-only draft PR](https://github.com/Zombiekilla25/project-sidecar/pull/5)

Performance figures are reported with their benchmark scope. Local certificates, acknowledgments, simulated frames and routed timing are not public shares, silicon hashrate or revenue.
