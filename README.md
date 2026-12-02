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

- **December 2 — RTX 3080 reference-geometry measurement:** A short physical SM86 run completed 22 deterministic M64/N64/K1024 candidates (4,194,304 protocol work units each) at **51.71 attempts/s** and **216.884 million protocol work units/s**. The 66 CUDA events matched the CPU oracle with no fallback; six fresh proofs passed the unchanged stock verifier. Summed device-kernel events measured **54,788,096 MACs in 4.971296 ms (11.021 GMAC/s)**. This is an offline fixture, not sustained mining or pool acceptance. Commercial TH/s equivalence is unestablished, and integrated GPU energy was not measured.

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

## Road to the first beta

- [x] Make RTX 3080 cards perform the required FP8 calculations.
- [x] Verify mining proofs with Pearl's official verifier.
- [x] Get the first accepted share on our own test pool using real Testnet2 work.
- [x] Receive live mining jobs from our own synchronized Testnet2 server.
- [x] Record repeated accepted shares on our own test pool.
- [x] Pass the first one-hour continuous mining test.
- [x] Complete the eight-hour aggregate stability test (interrupted and resumed).
- [x] Pass physical arithmetic tests on RTX 3060, 3060 Ti and 3070 cards.
- [x] Obtain independently verified private Testnet2 shares on RTX 3060, 3060 Ti and 3070 using remote proving.
- [ ] Qualify sustained multi-GPU remote mining and measure acceleration gains.
- [ ] Confirm acceptance on an independent public pool.
- [ ] Complete release packaging and licensing checks.
- [ ] Publish the first downloadable beta.

[Follow the first-hour mining milestone](https://github.com/Zombiekilla25/project-sidecar/issues/10#issuecomment-7250022917). These miner-reported private test-pool shares use real Testnet2 work, but are not external pool shares or network-accepted blocks. The aggregate campaign completed at 05:43 EST on November 29; this was not eight uninterrupted hours. The final campaign recorded 554 accepted and 11 rejected private shares (98.05% acceptance).

A bounded R1 private Testnet2 comparison measured 42 CPU V3 accepts and 52 CUDA-assisted accepts in roughly 20 minutes per arm, with a +23.82% difficulty-weighted-work point estimate. The reported rate-ratio uncertainty interval is 0.83–1.85, so the result does not establish a gain. It is not commercial TH/s or public-pool acceptance. [R1 comparison and scope](https://github.com/Zombiekilla25/project-sidecar/issues/12#issuecomment-7288554266).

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
