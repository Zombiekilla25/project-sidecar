<p align="center">
  <img src="assets/project-sidecar-logo.png" alt="Project Sidecar" width="512">
</p>

# Project Sidecar

**GPU and FPGA compute research for Pearl (PRL) and Quantus (QTC).**

Sidecar evaluates specialized computation against real protocol and verifier behavior. Every published result should state its exact source, workload, acceptance boundary, and hardware limits.

> **Experimental project:** There is no supported public miner or downloadable native binary. Internal release candidates are inactive. Local tests are not public mining shares, and native-binary redistribution is not cleared.

## Latest verified status — November 28, 2026

| Workstream | Verified result | Still open |
| --- | --- | --- |
| **PRL FP8 / RTX 3080** | Internal RC11 exact-package supervised localhost fixture passed **30/30 independent certificate checks** and recorded **27 durable local ACKs** across three arms. It measured **0.04497 verified certificates/s** and **0.04047 local ACKs/s**. CUDA search ran on two RTX 3080s without CPU fallback; the packaged CPU-v3 prover and stock fallback were both exercised. | Private fixture only. Public Testnet2 acceptance remains unverified; RC11 generic start remains disabled. |
| **Release integrity** | RC11 clean extraction verified **20,566 source entries** and passed **80/80 offline tests**. The sealed RC10 parent and previous releases remain unchanged. | Redistribution rights and complete dependency notices/SBOM are unresolved. No binary is published. |
| **Windows / SM120** | A separate Windows worker package passed source transfer checks and PowerShell 5.1 static/containment controls. Linux SM120 code and Windows build scripts have compile/static evidence. | The Windows worker lacks Python, Rust/Cargo, MSVC and PowerShell 7.4 in its account. No native Windows mining worker or physical RTX 5060 SM120 arithmetic run has passed. The observed GPU was busy and left untouched. |
| **Distributed CPU prover** | The exact upstream R1 lifecycle handoff passed **59/59 offline tests**, including explicit UDS bind and competing-listener refusal coverage. | That patch targets upstream R1; it does not match RC11’s R9 proof-pool factory and was not integrated. Windows/LAN and public operation remain unqualified. |
| **Quantus QPoW / FK33** | A pinned scalar candidate passed official-oracle regressions and AMD vendor-TAP simulation with eight expected response frames. | Simulation is not silicon mining. ES1 toolchain, compatible bitstream, board timing/CDC, and canary/rollback gates remain open. |

The RC11 rates are measurements from a bounded private fixture, not a head-to-head release comparison or network hashrate. Production miner restoration and an accepted share after testing are restoration evidence only; they do not mean RC11 found a public share. The SM120 worker package and upstream R1 lifecycle patch are separate components, not integrated RC11 features. See the [dated milestone report](docs/milestones/2026-11-28-release-and-quantus.md).

## Hardware and compatibility

| Hardware | Current status |
| --- | --- |
| RTX 3080 | Earlier exact-source CUDA and prover evidence exists. RC11 passed its supervised local fixture on two RTX 3080s; public mining is unverified. |
| RTX 3060 / 3060 Ti / 3070 / 3090 | Not mining-qualified by this release work. |
| RTX 5060 (SM120) | CPU reference and build preparation exist. Native Windows toolchain and physical GPU qualification remain pending. |
| SQRL FK33 / VU33P | Source-specific RTL and routed-design evidence exists; no fleet-ready mining image is qualified. FK0957 ES1 compatibility remains unresolved. |

Compilation, simulation, a local peer ACK, and a routed timing report are different evidence types. Results apply only to the exact tested source, executable, configuration, workload and device.

## Installation readiness

There is **no supported public installation procedure**. RC11’s generic start path is disabled. Ubuntu development checks do not qualify a live installation; HiveOS and RabidOS installation and recovery are unverified. The separate Windows worker cannot yet build or run its native suite under the current worker account.

Do not install an internal build over another miner, enable a service, change pool or payout settings, or copy CUDA libraries from another system. Use placeholder credentials in examples; never place a real wallet or password in a URL, shell history, log or issue.

## Roadmap

1. Qualify Linux startup, refusal, shutdown, rollback, supported-device checks and CPU fallback on the exact packaged artifact; keep generic dispatch disabled until those gates pass.
2. For public V4 work, first obtain named operator approval for the exact endpoint, account, verifier and session. Use only operator-assigned genuine work and correlate any accepted share receipt to the exact candidate. A share receipt is not a canonical block claim.
3. Keep Linux and Windows release candidates separate, with exact source/runtime pins and independent tests for each.
4. Provision the Windows build dependencies, then run CPU-only package tests before any separately approved SM120 GPU work.
5. Adapt distributed lifecycle handling to RC11's actual proof-pool factory and submission boundary; do not apply upstream R1 patches across mismatched source.
6. Complete dependency notices, SBOM and written native-binary redistribution rights before publishing binaries.
7. Qualify GPU models individually and document supported drivers and toolchains.
8. Close FK33 board clock, CDC, silicon-revision, image-compatibility and rollback requirements before any canary.
9. Publish concise, source-pinned milestone updates when evidence changes; keep detailed tests in dated reports.

## Development and evidence

- [Latest PRL FP8 and Quantus milestone](docs/milestones/2026-11-28-release-and-quantus.md)
- [Public status update workflow](docs/public-status-update-workflow.md)
- [Project progress and open gates](https://github.com/Zombiekilla25/project-sidecar/issues/3)
- [Quantus QPoW / FK33 workstream](https://github.com/Zombiekilla25/project-sidecar/issues/4)
- [Documentation-only draft PR](https://github.com/Zombiekilla25/project-sidecar/pull/5)

Local certificates, acknowledgments, simulated frames and routed timing are not public shares, silicon hashrate or revenue.
