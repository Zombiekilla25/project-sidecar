<p align="center">
  <img src="assets/project-sidecar-banner.jpg" alt="Project Sidecar — CPU, GPU and FPGA concept artwork" width="1000">
</p>

# Project Sidecar

**Giving your hardware a new lease on life.**

Project Sidecar is developing software to help existing hardware work better together, starting with a Linux miner for Pearl (PRL) FP8 Testnet2 on NVIDIA RTX 30-series graphics cards, with CPU-assisted proving. Our longer-term goal is to combine CPUs, GPUs and available memory across computers, with optional FPGA acceleration.

## Support Project Sidecar

[![Support Project Sidecar on GoFundMe](https://img.shields.io/badge/GoFundMe-Support%20Project%20Sidecar-02a95c?style=for-the-badge&logo=gofundme&logoColor=white)](https://gofund.me/4b57b60df)

Help us give existing computer hardware a new lease on life. Contributions can help support FPGA development tools and licensing, hardware compatibility testing, performance research, additional operating-system support, and secure distributed computing development.

Our goal is to keep Sidecar free to use without adding our own developer fee. Separately supplied third-party mining backends and pools may have their own fees.

Donating is entirely optional. Sharing the project, testing the beta and reporting bugs are also valuable ways to help.

**[Support Project Sidecar on GoFundMe](https://gofund.me/4b57b60df)**

## Download the Linux source beta

**[Open the beta release and download its assets](https://github.com/Zombiekilla25/project-sidecar/releases/tag/1.3.6-rc6i-r3g2-linux-alpha-source-candidate)**

Start with the [installation and verification guide](https://github.com/Zombiekilla25/project-sidecar/releases/download/1.3.6-rc6i-r3g2-linux-alpha-source-candidate/INSTALL_LINUX_V3.md) and the [published verification values and checksums](docs/release-verification.md). This is a source distribution for Ubuntu 24.04 x86-64 under the pinned toolchain, with the documented RTX 3080 fixture qualification.

Use the named release asset `sidecar-1.3.6-rc6i-r3g2-v3-source.tar.gz` and its accompanying verification files. GitHub's automatically generated repository source snapshots are not the installer archive.

## Current status — December 7, 2026

### Latest development highlights — December 7

| Development area | Verified progress | Remaining qualification |
| --- | --- | --- |
| **FK33 / FPGA research** | Nine production-target VU33P bitstreams are archived. **0308 closed at 155.556 MHz** with **+0.696 ns setup / +0.001 ns hold**. It builds fresh operands on chip, reuses resident B and matched 512 stock digests in the digital board test. [0309 batch simulation](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7503769681) matched another 512 digests with two fresh A sweeps and one resident B; modeled cold-plus-warm transport fell from 190.480 to 110.690 ms at 100 kHz. [Host preparation](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7503941406) separately measured 139.058 to 2.017 ms median. **0309 closed at 155.556 MHz** with **+0.087 ns setup / +0.010 ns hold**. [0309 route and BitGen](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7504862318). [0310 autonomous nonce-range digital test](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7505501422) covered 1,024 distinct trials across four fresh A commitments; [host readiness model](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7505741461) reduced the four-sweep modeled cold wall from 309.65 to 101.65 ms at 100 kHz. No 0310 routed image or physical rate established. [0308 route and BitGen](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7501358568) · [0307 fixed-operand diagnostic](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7498383876) · [0301–0306 archive](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7485838733) | 0301 remains the first physical-share candidate. The fitted card still needs a supported image, verified restoration of its current workload and a dedicated test window. Physical PRL hashrate and board power remain unmeasured. |
| **Native current-PRL CPU research** | A two-row AVX2 fold reached **174,681 offline tiles/s** on one core versus 170,848 in the matched search. Across the full local proof and acknowledgment path it reached **143,369 tiles/s** versus 140,160. An earlier four-core search reached 302,246 tiles/s. [Matched workloads](docs/benchmarks.md#two-row-avx2-search-and-local-settlement) · [167,044 tiles/s operand-generation run](docs/benchmarks.md#vectorized-current-prl-operand-generation) | Pool-accepted mining rate requires a live trial. |
| **Native current-PRL CUDA research** | Matched single-core baseline versus the same host core plus RTX 3080: 89,899 → 132,455 candidate tiles/s (**+47.34%**). [Matched CUDA benchmark](docs/benchmarks.md#december-7-utc--matched-resident-b-and-cuda-rank-folding-research) | End-to-end public-pool mining qualification. |
| **Native PRL job lifecycle** | Resident-B AVX2 local diagnostic run processed **16,257,024 tiles in 120.028 s** (135,443 tiles/s reported), with **186 matching local V5.3 acknowledgments**, 29 stale jobs fenced and zero external sends. Earlier 164-acknowledgment run preserved. A [matched resident encoder fixture](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7503866867) increased whole-path throughput from 125,101 to 130,161 tiles/s, with 16 local acknowledgments per method. [Local settlement evidence](docs/benchmarks.md#december-8-utc--resident-b-avx2-local-settlement-and-opening-cache) | Independent external pool acceptance and sustained mining measurements. |
| **Next Linux customer release** | Unsigned R6 dual-mode candidate passed two final native builds, matching all five output roles, and CPU ABI checks; two further inert runtime fixtures passed, as did the [archive-backed watchdog and explicit-restart fixture](https://github.com/Zombiekilla25/project-sidecar/issues/15#issuecomment-7496798716). [R6 milestone](https://github.com/Zombiekilla25/project-sidecar/issues/15#issuecomment-7492979973) | Clean installation, runtime qualification, rights clearance and signing. Current signed beta remains unchanged. |
| **Native FP8 Testnet2 research** | Four- to eight-thread proof comparison: 20,138.55 → 41,299.12 independently credited expected work/s (**+105.07%**). [FP8 results](docs/benchmarks.md#december-67-utc--native-fp8-serial-live-proof-thread-scaling) | Replication and exact-build qualification; no independent public-pool claim. |

[![Current PRL offline one-core AVX2 comparison: +55.92% distinct tile throughput](assets/native-prl-search.svg)](docs/benchmarks.md#december-7-utc--matched-avx2-full-sweep-and-local-settlement)

Separate offline current-PRL research graphic; not a replacement for the native FP8 accepted-work chart.

These results represent separate experiments, not cumulative gains. FPGA production-target bitstreams are not qualified images for fitted ES1 devices. Native current-PRL tile rates, private FP8 credited work, and external-miner TH/s are different measurements.

[Today's engineering record: #89](https://github.com/Zombiekilla25/project-sidecar/pull/89) · [#90](https://github.com/Zombiekilla25/project-sidecar/pull/90) · [#91](https://github.com/Zombiekilla25/project-sidecar/pull/91) · [Complete benchmark ledger](docs/benchmarks.md)

### Published Linux source beta

**The first Linux source beta is publicly available as a GitHub prerelease.** It was published on December 6, 2026, at **07:01 AM Eastern (12:01 UTC)** after offline signing and full V3 verification.

The published source archive `6db8ec9d…` has affirmative maintainer technical and source-only redistribution decisions, a detached signature from the established release key, and a verified sequence-2 release index. GitHub reports all eight assets uploaded, with every SHA-256 matching the finalized package. The repository notice below publishes the verification values separately from the release assets.

The physical qualification remains the R4 run on Ubuntu 24.04 x86-64 with one RTX 3080. Its two native builds matched across all five normalized outputs using distinct Cargo homes, and the CPU ABI checks passed. Clean installation, installed check/config/status, the 33,920-word CPU/CUDA arithmetic comparison, offline search, a fresh independently verified proof, corrupted-proof rejection, and separate managed uninstall passed. The distribution candidate replaces one audit test with synthetic inputs and updates its two outer checksum records. Its unchanged components use that R4 evidence under the maintainer's documented applicability decision; no new native build or physical run of the sanitized archive is claimed.

On private Testnet2, the instrumented native RTX 3080 search and four-thread CPU prover delivered **21,081.40 effective FP8 H/s** through drain. The private pool independently verified and recorded **37 accepted shares** from the scored cohort. [Scored hardware baselines and accounting](docs/benchmarks.md)

On December 6, one RTX 3080 and an i9-9900K completed 7,000 distinct offline search attempts and **32 independently verified certificates in 30.41 minutes**. A matched experimental resident-producer follow-up completed 37 certificates in 30.46 minutes, improving full-wall verified certificate throughput from 1.052 to 1.215/min (+15.44%). Both runs used four CPU equivalents, a fixed RegressionNet job and independent verification with corruption controls; neither submitted pool work. [Fresh producer](docs/run-logs/2026-12-06-native-linked-fp8.md) · [Resident producer and paired chart](docs/run-logs/2026-12-06-native-resident-prover.md) · [Performance measurements](docs/benchmarks.md)

The offline fixture completed 200 attempts at **279.63 attempts/s** and one complete proof phase in **58.8592 seconds**. It submitted no pool work. Long-duration mining stability, independent public-pool compatibility, profitability, and additional GPU models remain unqualified. See the [qualification history](docs/run-logs/2026-12-06-linux-beta-r4-qualification.md), [performance notes](docs/benchmarks.md), and [Linux beta milestone](https://github.com/Zombiekilla25/project-sidecar/issues/15).

### Official release-verification notice

**Maintainer:** `Zombiekilla25`  
**Official download location:** [Project Sidecar Releases](https://github.com/Zombiekilla25/project-sidecar/releases)

| Verification value | Expected identity |
| --- | --- |
| V3 trust-policy SHA-256 | `a87c8b5944c33883da10b04d8e9ad09dca394c74fbed897e085cedf0d30ebb61` |
| Release-signing key fingerprint | `B110B00FE15D32D02E58557BBD6B04D03FE62090` |

Read the [complete verification notice and exact candidate asset checksums](docs/release-verification.md). This is a repository reference separate from the downloadable release assets; it uses the same GitHub account and hosting. The [published beta assets](https://github.com/Zombiekilla25/project-sidecar/releases/tag/1.3.6-rc6i-r3g2-linux-alpha-source-candidate) match this notice.

## Initial Linux source beta

| Area | Initial scope |
| --- | --- |
| Operating system | Ubuntu 24.04 x86-64, with the documented NVIDIA driver, CUDA and build toolchain |
| GPU mining | Individually qualified NVIDIA RTX 30-series models; qualification of one model does not qualify the whole family |
| CPU role | CPU-assisted proof generation for the GPU mining path; standalone CPU-only mining is separate work |
| Setup and removal | Configuration, useful logs/status, start/stop, recovery, rollback and clean uninstall must work through the actual package |
| Network | Pearl FP8 Testnet2; independent public-pool compatibility is tracked separately |
| Cost | Intended to be free to use with no developer fee; Testnet2 does not provide production mining earnings |

Native Windows is an active, separately gated development track; native RTX 5060 hardware qualification is pending. HiveOS, RabidOS, AMD, distributed proving and FPGA acceleration remain separate qualification tracks. None is a prerequisite for the initial Linux beta.

### Completed release milestones

This checklist covers the selected source-only candidate `6db8ec9d…`. R4's native and physical observations retain their original artifact identity and apply only to unchanged components under the recorded maintainer decision.

- [x] Qualify the R4 Cargo-path correction with matching outputs from two build roots and CPU ABI positive/negative controls.
- [x] Complete the R4 archive's clean-user installation, setup, installed quick check and separate managed uninstall.
- [x] Independently verify the R4 quick-run proof and reject its corrupted-proof control.
- [x] Complete the sanitized successor's affected-behavior/source checks and document evidence applicability.
- [x] Record the exact-artifact technical and source-only rights decisions and prepare the sequence-2 release index.
- [x] Complete offline production signing, full V3 verification, and final asset checksum checks.
- [x] Publish the trust-policy digest, signer fingerprint and candidate checksums in this repository.
- [x] Complete the owner's publication action and verify all eight uploaded release assets.

A public-pool result, a new performance record or completion of every research milestone is not required to close the initial beta milestone.

## Why Project Sidecar?

[![Native FP8 private Testnet2 serial proof-thread comparison: +105.07% independently credited expected work per second versus four threads](assets/sidecar-fp8-live-thread-scaling.svg)](docs/benchmarks.md#december-67-utc--native-fp8-serial-live-proof-thread-scaling)

**Measured development result:** one RTX 3080 and Core i9-9900K, four, six and eight proof threads. 20,138.55 → 28,514.25 → 41,299.12 credited expected work/s, each 30-minute scored interval plus drain. Eight-thread research follow-up: +44.84% versus six, +105.07% versus four; one window each, corrected controller and exact eight-thread build reconciliation pending. [Full evidence and caveats](docs/benchmarks.md#december-67-utc--native-fp8-serial-live-proof-thread-scaling). Not a distributed, FK33, or public-pool result. The previous illustration below is retained as historical context.

Our long-term proposal is to let separate computers and accelerators cooperate, so search work can continue while another system handles proving. The illustration below shows that proposed architecture; those distributed proving and FPGA capabilities are not part of the current beta.

![Concept illustration of distributed mining: an Octominer GPU rig searches while separate computers and an FPGA are proposed to handle proving. The lower panel compares measured one-GPU and three-GPU private Testnet2 runs on one rig; it is not a measurement of distributed proving.](assets/sidecar-distributed-mining.png)

*The architecture is a proposal, not a shipped feature. The measured panel reports private Testnet2 results from one versus three GPUs on a single rig (18 versus 21 accepted shares and about 14,180 versus 16,492 difficulty-weighted work units per second). It does not measure cross-computer proving, FPGA acceleration, public-pool mining, or the proposed architecture as a whole.*

## Active workstreams

The Linux source beta is published. **These milestones track beta feedback and further qualification, performance, integration and platform work.**

| Workstream | Current position | Priority |
| --- | --- | --- |
| [Linux beta — #15](https://github.com/Zombiekilla25/project-sidecar/issues/15) | Source-only beta published; installation feedback and broader qualification remain tracked. [Unsigned R6 two-build and CPU ABI milestone](https://github.com/Zombiekilla25/project-sidecar/issues/15#issuecomment-7487542977) passed; clean installed runtime and rights/sign-off remain open. | Beta feedback |
| [Mining performance — #12](https://github.com/Zombiekilla25/project-sidecar/issues/12) | One RTX 3080/i9-9900K measured **21,081.40 effective FP8 H/s** over 1,815.49 s including drain, with **37 independently recorded private-Testnet2 accepts**. A subsequent [live serial A/B](https://github.com/Zombiekilla25/project-sidecar/issues/12#issuecomment-7463244427) measured 28,544.10 versus 26,652.70 eligible-ticket H/s (hard cancel versus bounded discard), and 20,388.67 versus 20,169.63 target-weighted accepted work/s; keep hard cancel as default. The separate offline resident-prover comparison measured +15.44% verified certificates/min. [Merged GPU lookahead comparison #75](https://github.com/Zombiekilla25/project-sidecar/pull/75) raised eligible normalized work/s from 21,864.69 to 41,360.79 (+89.17%) but reduced independently credited expected work/s from 20,138.55 to 18,130.77 (−9.97%); the serial default remains. A [matched offline CPU trial](https://github.com/Zombiekilla25/project-sidecar/issues/12#issuecomment-7467182061) with one Core i9-9900K increased verified proofs/min from 1.163 to 1.551 (+33.43%) when moving from four to six threads; three distinct witnesses passed independent verification in each arm. The [live serial proof-thread comparison](https://github.com/Zombiekilla25/project-sidecar/issues/12#issuecomment-7468392905) measured **20,138.55 → 28,514.25 independently credited expected work/s (+41.59%)**, 35 versus 49 credits with 30-minute scoring plus drain per arm, one RTX 3080 and i9-9900K. One window each; reverse-order replication and shipping-default qualification pending. A separate eight-thread offline trial measured 1.8104 verified proofs/min; the [live eight-thread research follow-up](https://github.com/Zombiekilla25/project-sidecar/issues/12#issuecomment-7469006689) measured **41,299.12 credited expected work/s**, 71 accepts and one reject over 1,802.68 s (+44.84% versus six threads, +105.07% versus four); exact build reconciliation and replication pending; [campaign cleanup confirmed and reverse-order trial stopped without a score](https://github.com/Zombiekilla25/project-sidecar/issues/12#issuecomment-7469547102). Ledger update [#79](https://github.com/Zombiekilla25/project-sidecar/pull/79) is under review. [Hardware ledger](docs/hardware/README.md) · [Submission accounting and proof timing](docs/milestones/2026-12-06-testnet2-accounting.md). | Post-beta optimization |
| [Current PRL mainnet — #49](https://github.com/Zombiekilla25/project-sidecar/issues/49) | [Completed 30-minute baseline](https://github.com/Zombiekilla25/project-sidecar/pull/59): one RTX 3080 at 220 W cap, 109.00 TH/s miner-reported, 209.66 W mean board draw, 69 °C peak, 17/0/0 backend accept/reject/stale acknowledgments. Pool-side confirmation unavailable. [Merged hardware ledger #72](https://github.com/Zombiekilla25/project-sidecar/pull/72) also records one healthy RTX 3060 Ti 8 GiB on Ubuntu 22.04.5: 72.518 TH/s over 1,780.511 s of rate coverage in a 30-minute scored window after 5-minute warmup, 20 backend accepts, 183.69 W mean board draw, 70 °C peak at its existing 200 W limit. Independent pool data and reject/stale deltas unavailable. A separate RTX 3060 8 GiB completed 30 minutes of current PRL at its existing 170 W cap: 54.437 TH/s over 1,780.614 s rate coverage, 145.84 W mean board draw, 61 °C peak, nine backend accepts; independent pool rate and reject/stale deltas unavailable ([merged ledger PR #76](https://github.com/Zombiekilla25/project-sidecar/pull/76)). A separate [RTX 3060 12 GiB retest](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7465664147) completed 30 minutes with SRBMiner 3.9.3 at the existing 170 W cap: 55.235 TH/s over 1,740.612 s of rate coverage, 156.25 W mean board draw, 72 °C peak and seven backend accepts; independent pool statistics and reject/stale deltas unavailable. A separate [RTX 3070 8 GiB retest](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7466238503) completed 30 minutes at the existing 220 W cap: 66.746 TH/s over 1,770.537 s of rate coverage, 80.17 W mean board draw, 52 °C peak and 13 backend accepts; independent pool and reject/stale counts unavailable. The earlier RTX 3060 12 GiB (55.100 TH/s) and RTX 3070 (66.800 TH/s) SRBMiner 3.9.0 runs stopped early on the progress watchdog and remain separate partial observations. The [SRBMiner 3.9.3 development adapter](docs/prl-mainnet-srbminer.md) is merged in [PR #50](https://github.com/Zombiekilla25/project-sidecar/pull/50); an unsigned two-mode PRL1 installer candidate passed 28 focused tests with an isolated lifecycle fixture; exact native build/ABI, technical and rights qualification, and signing remain pending. [Unsigned PRL1r5 preflight and adapter candidate](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7469547530): six runner and 19 adapter tests passed; no fresh build or GPU execution. The [unsigned R6 seed capture](docs/qualification-progress.md#december-7-utc--unsigned-prl-r6-seed-capture-and-local-winner-checks) matched five normalized outputs across two Cargo homes; [Final two-build comparison and CPU ABI](https://github.com/Zombiekilla25/project-sidecar/issues/15#issuecomment-7487542977) subsequently passed; clean install/runtime and rights gates remain open. Separate [offline native current-PRL CUDA research](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7486025657) measured 89,899 → 132,455 candidate tiles/s (+47.34%) on one host core versus the same core plus one RTX 3080, including initialization and transfers; not a mining hashrate. A [separate local diagnostic job-loop](docs/benchmarks.md#december-7-utc--native-current-prl-local-job-loop) processed 9,369,344 tiles in 120.559 s with 129 durable local acknowledgments and zero external submissions. The signed published beta is unchanged. | Customer integration |
| [Public pools — #10](https://github.com/Zombiekilla25/project-sidecar/issues/10) | Private Testnet2 acceptance does not establish independent public-pool compatibility | Separate integration |
| [Distributed proving — #13](https://github.com/Zombiekilla25/project-sidecar/issues/13) | Protocol tests and remote pilot exist; recent off-host proof and verifier trials stopped before completion. A [stale-receipt fix](https://github.com/Zombiekilla25/project-sidecar/issues/13#issuecomment-7469554401) passed 11/11 offline tests in each of two fixture executions; native concurrent proof and cleanup remain unqualified. No matched multi-host throughput result. [Hardware ledger](docs/hardware/README.md). | Follow-on feature |
| [Native Windows — #11](https://github.com/Zombiekilla25/project-sidecar/issues/11) | RTX 5060 host ran verified x64 Python 3.12.10; native toolchain identities and an empty bounded Job Object were checked. [Native host milestone](https://github.com/Zombiekilla25/project-sidecar/issues/11#issuecomment-7461776632). Native compilation awaits the CPU-package temperature publisher and fresh allocation; install lifecycle and GPU execution remain unqualified. | Active release track |
| [FPGA accelerators — #4](https://github.com/Zombiekilla25/project-sidecar/issues/4) | [Pearl W3 proof-component timing](docs/qualification-progress.md#pearl-w3-accelerator-implementation) closed at 150 MHz on the production target. The separate [current-PRL native mailbox](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7461851862) passed 62 simulated-card replies, including producer replay. A fresh-checkout producer/backend and bounded USER bridge passed offline replay and focused checks ([merged PR #68](https://github.com/Zombiekilla25/project-sidecar/pull/68)). The separate PHK/digest canary [production-target route](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7463520960) closed timed paths at 175 MHz (+0.668/+0.019 ns setup/hold); the [matched elastic-ingress successor](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7464705761) routed all 9,607 nets at the same modeled frequency (+0.722/+0.020 ns setup/hold), shifting the worst setup path to BLAKE3. A [matched synthetic FP8 Stage 1 paired-row RTL experiment](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7467075322) reduced cycles from 57,442 to 45,178 (−21.35%) with exact cap/path parity; production-target synthesis used 45,331 LUTs and 48 DSPs, with +3.696 ns estimated setup and −0.160 ns pre-route hold at a 150 MHz constraint. The new candidate is not routed or physically measured. [Additional matched RTL fixtures and current-PRL host checkpoint](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7469546669): 70,295 → 22,344 simulated kernel cycles for one vs four hash contexts, and 11 local PHK 0301 host tests passed; these are offline results. [Host-compatible 0301 production route](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7470232143) now closes at 175 MHz core / 5 MHz diagnostic TAP (+0.444/+0.009 ns setup/hold, 10,599/10,599 nets, zero unsafe or unknown CDC endpoints); independent FIFO endpoint audit passed. The distinct 0302 streamed-tile R3 route also closes (+0.312/+0.012 ns, 17,121 nets), removing both R2 reset fan-out findings; vendor-model replay matched 431 replies. The separate [0303 resident-operand production route](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7472074065) closed 175 MHz core / 5 MHz TAP (+0.044/+0.012 ns setup/hold, 18,177 nets, zero DRC, 588 safe CDC crossings); simulated warm-tile transport still exceeds the qualified scan cap. The relocatable 0301 ES1 preparation packet and host closeout fixtures passed offline checks. The [0304/0305 batched-operand experiments](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7473376893) closed production-target timing at 175 MHz core / 5 MHz modeled TCK. The 0305 cold-fit scripted host completed a fresh session in **100 scans versus 292 for 0304 (−65.75%)**, within the 128-scan budget (116 with 16 extra polls); vendor RTL matched both original-target miss and diagnostic hit. 0305 routed all 17,743 nets (+0.066/+0.019 ns setup/hold, zero DRC and unsafe/unknown CDC). These are simulated transport and production implementation results, not physical USB latency or mining throughput. The separate [0306 offline seeded-B and paired-host checkpoint](docs/qualification-progress.md#december-7-utc--seeded-b-generator-phk-0306-paired-host-fixtures-and-cpu-reference) matched 2,048 stock words in a 30,482-cycle generator simulation and two host-fixture digests; an offline CPU reference matched 1,280 candidate decisions. The initial paired RTL elaboration failed; the [subsequent 0306 vendor-model and production route](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7485944563) passed (+0.209/+0.014 ns, 33,445 nets, zero DRC/unsafe CDC) and [all six production-target BitGen calls](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7485838733) completed with independently checked archive hashes. Separate offline CPU sweeps reached 67,385.34 tiles/s on one core and 302,245.93 on four cores; no physical FPGA speedup or mining rate established. The [separate matrix-commitment RTL](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7485838733) matched 10,877 stock compression records; registered production-target paths met internal setup/hold (+0.385/+0.041 ns at 175 MHz), but the full external hold gate remains failed (−0.050 ns). The qualified host selects 0301 for the first physical trial. Physical trials and mainnet accepts remain zero; ES1-compatible tooling, entitlement and candidate/rollback qualification remain required. | Separate research |

## Development record

The homepage summarizes current readiness. Detailed measurements, earlier candidate checklists and dated engineering results are retained in the history:

- [December 6 — first Linux source beta publication](docs/run-logs/2026-12-06-linux-source-beta-release.md)
- [December 6 — corrected Linux beta qualification](docs/run-logs/2026-12-06-linux-beta-r4-qualification.md)
- [December 5 — clean-user build reproducibility diagnosis](docs/run-logs/2026-12-05-linux-beta-reproducibility.md)
- [December 4 homepage snapshot and earlier engineering milestones](docs/milestones/2026-12-04-readme-history.md)
- [Earlier November development history](docs/milestones/2026-11-28-readme-history.md)
- [Performance measurements and hashrate methodology](docs/benchmarks.md)
- [Changelog](CHANGELOG.md)
- [Public logging and evidence policy](docs/logging.md)

Measurements must retain their original scope. Search attempts, verified proofs, accepted shares, sampled GPU energy and whole-system performance are different measurements. Private Testnet2 results do not establish public-pool compatibility or commercial mining performance.

## Longer-term direction

Following the first beta, we plan to improve useful work rate and efficiency, qualify additional hardware, and develop a local-first Sidecar Hub with lightweight clients. Planned features include secure pairing, hardware discovery, monitoring and user-controlled resource scheduling across enrolled computers. Network discovery alone will not grant permission to run work.

We plan to leave overclocking and power tuning to existing tools such as HiveOS, RabidOS and MSI Afterburner. The Hub, distributed acceleration and FPGA support remain development goals.

## Follow our progress

- [Founding vision](docs/vision.md)
- [Engineering roadmap](docs/roadmap.md)
- [Network security requirements](docs/security-architecture.md)
- [Vulnerability disclosure policy](SECURITY.md)
- [Development milestones and issues](https://github.com/Zombiekilla25/project-sidecar/issues)
- [Releases](https://github.com/Zombiekilla25/project-sidecar/releases)
- [Technical reports](docs/milestones/)

**Our goal is to make the hardware you already own useful for longer.**
