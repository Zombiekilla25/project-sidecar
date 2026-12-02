<p align="center">
  <img src="assets/project-sidecar-logo.png" alt="Project Sidecar" width="512">
</p>

# Project Sidecar

**Giving your hardware a new lease on life.**

Project Sidecar is developing open-source software to help existing hardware work better together, starting with a cryptocurrency miner designed to keep NVIDIA RTX 30-series graphics cards useful for mining Pearl (PRL) after its upcoming FP8 mining update. Our longer-term goal is to combine CPUs, GPUs and available memory across computers, with optional FPGA acceleration.

## What are we trying to do?

Many miners are concerned that their older graphics cards will no longer be able to mine Pearl after the update. We're working on software that allows those cards to perform the required calculations, even though they lack native FP8 hardware.

Our first goal is simple: **get a working miner into people's hands.** We can improve its speed later.

## Where are we now?

**In development — not yet available for download.**

**December 2 — exact R3f installed quick:** The sealed build pair and CPU ABI controls passed; the exact package installed in a disposable environment and its setup wizard completed with mining disabled. The installed offline quick completed 200 M16/N16/K1024 candidates in **0.765283 s (261.34 attempts/s)**; the 33,920 arithmetic-oracle words passed, one fresh proof passed the unchanged verifier, and a corrupted proof was refused. The package's declared M×N×K accounting is **68.509 million units/s** (262,144 units per attempt), not commercial FP8 TH/s. Sampled GPU-board energy was estimated at 74.58 J over 0.797 s of telemetry coverage; CPU/system energy and sustained mining efficiency were not measured. Private Testnet2 and full removal/recovery qualification remain pending.

- **December 2 — RTX 3080 reference-geometry measurement:** A short physical SM86 run completed 22 deterministic M64/N64/K1024 candidates (4,194,304 protocol work units each) at **51.71 attempts/s** and **216.884 million protocol work units/s**. The 66 CUDA events matched the CPU oracle with no fallback; six fresh proofs passed the unchanged stock verifier. Summed device-kernel events measured **54,788,096 MACs in 4.971296 ms (11.021 GMAC/s)**. This is an offline fixture, not sustained mining or pool acceptance. Commercial TH/s equivalence is unestablished, and integrated GPU energy was not measured.

- **December 2 — RTX 3080 fixed-work reference-geometry search:** A source-pinned offline run completed **2,048 M64/N64/K1024 candidates** (4,194,304 protocol-accounting units each; **8.590 billion total**) in **41.839 s active search**: **48.949 attempts/s** and **205.308 million protocol-accounting units/s**. The 6,144 CUDA events matched the CPU oracle with no fallback; summed device kernels measured **5,100,273,664 MACs in 0.501186 s (10.176 GMAC/s)**. Sixteen first-hit proof files passed the unchanged stock verifier, and 16 corrupted controls were refused. Sampled GPU-board energy was **4.746 kJ over 44.364 s** of observer coverage; peak GPU temperature was 63 °C. This was a bounded offline fixture, not pool mining or a sustained proof-rate result; accepted mining work is null. No commercial TH/s conversion is established.

- We've successfully tested the required calculations and verified mining proofs on RTX 3080 cards in our local test environment.
- Our first RTX 3080 FP8 share has been accepted by our own test pool using real Pearl test-network work.
- **November 28 breakthrough:** An RTX 3080 passed our first one-hour FP8 mining test, recording 59 accepted shares on our own synchronized Testnet2 pool. On November 29, the eight-hour aggregate private-pool stability campaign completed, including two watchdog interruptions and guarded resumptions.
- **November 29 (evening):** RTX 3060 (12GB), 3060 Ti (8GB) and 3070 (8GB) passed physical CUDA arithmetic checks on retained fixtures, including parallel operation on a mining rig. Subsequent short live tests on all three models produced independently verified private Testnet2 shares using a separate computer for proving. Sustained multi-GPU throughput and acceleration gains are still unqualified.
- The exact internal RC6b package passed 15-minute and 60-minute private Testnet2 runs on one RTX 3080, recording 43 verified shares and zero rejects across both runs. Its offline suite passed 64/64, and clean install/uninstall checks passed. This qualifies only the tested private-pool and RTX 3080 scope; redistribution clearance remains pending.
- **November 29 breakthrough:** A retained witness sent from one computer to another over an authenticated LAN connection produced a fresh proof accepted by the unchanged official verifier. This established cross-computer proof generation for one offline fixture; subsequent live private mining tests demonstrated the remote proving path on three additional Ampere models. Sustained acceleration remains unverified.
- Windows support and broader cooperation between multiple computers are in development.
- In a matched offline CPU proving test, four threads delivered 64.83 independently verified proofs/hour versus 37.98 at two threads (+70.7%). All eight fresh certificates passed a separate unchanged verifier. This measures single-host proof throughput, not mining throughput or distributed acceleration.
- The reproducible source-only Ubuntu 24.04 Linux alpha candidate passed 908/908 source-manifest checks and 29/29 focused offline tests. Its source archive contains no native binaries, and an external build receipt records Ubuntu 24.04/glibc 2.39 with SM86. Exact-artifact qualification for the release path, installation and redistribution clearance remain pending.

- **December 1 RC6h private stability:** The exact internal source candidate completed a 3,600.50-second private Testnet2 phase on one RTX 3080: 80 independently verified shares accepted, 1 stale share rejected, 12 durable epoch closures across 11 rollovers, 50 independently verified accepted candidates after changed job and pool generation, and zero worker failures. GPU ownership was restored and the scoped endpoint stopped. This is private Testnet2 evidence, not public-pool acceptance.
- Its separate offline quick passed 33,920 arithmetic-oracle words and produced a fresh proof accepted by the unchanged verifier (46.35 s proving, 9.19 s verification); the corrupted-proof control was rejected. These fixture timings are not mining throughput.
- A retained-fixture offline prover comparison verified 8/8 fresh proofs and rejected 8/8 corrupted controls. After excluding cold verifier startup, serial measured 85.08 verified proofs/h versus 83.44 for overlap; both paired comparisons favored serial. The result shows no overlap throughput gain.
- A separate two-thread, offline native-columns16 full-proof comparison produced 8/8 fresh certificates accepted by the unchanged verifier. Stock measured 31.35 verified proofs/h versus 30.89 for columns16; the experimental candidate was slower in all four matched pairs and saved only 97 MiB (1.2%) peak RSS. It was not promoted; stock remains the default. [Full comparison on issue #12](https://github.com/Zombiekilla25/project-sidecar/issues/12#issuecomment-7329986138).

Independent public pool acceptance and uninterrupted long-duration stability are not yet confirmed. There is no public miner release at this time.

**December 2 — exact R3f private qualification (idle-only):** The installed internal candidate completed a 780.85-second single-RTX-3080 private Testnet2 phase with **12 independently verified accepted shares, 0 rejects, 2 job rollovers, 9 stale-proof cancellations, and 0 worker failures**. The run completed 30,568 CUDA attempts (39.15 attempts/s) and 128,916 difficulty-weighted internal accounting units/s; seven accepted candidates came from changed job contexts. This was one bounded idle-only qualification, not multi-GPU scaling or public-pool acceptance. The rig returned to idle without restarting mining. Mean proof-build time was 43.26 s; median queue-to-durable-verified-ack was 79.16 s, which includes verifier/receipt timing and is not pure proof latency. GPU-board estimates were 87.42 kJ over 832.49 s of telemetry including setup and teardown; CPU and whole-system energy were unavailable. Redistribution clearance and final release qualification remain pending.

## First Linux beta checklist

The first beta targets the exact qualified Ubuntu 24.04 package and supported NVIDIA RTX 30-series configurations. Testnet2 is the private qualification network.

- [x] Demonstrate the required FP8 calculations and verify proofs with Pearl's unchanged verifier.
- [x] Obtain repeated accepted shares on the private Testnet2 test pool, including single-GPU stability and the separately reported multi-model short tests.
- [ ] Complete exact-artifact RC6i-R3f qualification, including a clean customer install, setup, start/stop, recovery and uninstall workflow.
- [ ] Complete dependency redistribution and licensing review for the exact package.
- [ ] Finish model-specific support checks that are part of the published beta scope.
- [ ] Obtain final release clearance and owner approval before publishing a downloadable beta.

The current exact-artifact release qualification is still in progress. Earlier private Testnet2 and offline results do not establish that the current package has passed installation or release checks.

## Post-beta development goals

- [ ] Qualify sustained multi-GPU remote mining and measure gains with independently verified work.
- [ ] Qualify authenticated distributed proving across enrolled computers.
- [ ] Confirm compatibility and accepted work with an authorized independent public FP8 pool. No compatible public endpoint has been verified; public-pool acceptance is not a first-beta requirement. Testnet2 results do not count as public-pool acceptance. See [issue #10](https://github.com/Zombiekilla25/project-sidecar/issues/10).
- [ ] Develop Windows/RTX 50-series and AMD support.
- [ ] Continue FPGA/FK33 research after separate licensing and qualification.

## Planned support

| Hardware and software | Goal |
| --- | --- |
| NVIDIA RTX 30-series | First priority |
| NVIDIA RTX 50-series | Additional support |
| Linux, HiveOS and RabidOS | Simple mining setup |
| Windows | Native command-line miner |

The miner is intended to be free to download, with open-source code and a clearly disclosed developer fee. Release and redistribution requirements still need to be completed.

We plan to leave overclocking and power tuning to existing tools such as HiveOS, RabidOS and MSI Afterburner.

## What's next?

1. Get Pearl mining working on RTX 30-series cards.
2. Test more graphics cards and improve performance.
3. Make the miner easy to install and use.
4. Develop shared CPU and GPU acceleration across multiple computers.
5. Explore additional mining algorithms and a browser-based monitoring dashboard, with FPGA acceleration as a lower-priority research direction.

## Follow our progress

- [Development roadmap and issues](https://github.com/Zombiekilla25/project-sidecar/issues)
- [Releases](https://github.com/Zombiekilla25/project-sidecar/releases)
- [Detailed engineering history](docs/milestones/2026-11-28-readme-history.md)
- [Technical reports](docs/milestones/)

**Our goal is to make the hardware you already own useful for longer.**
