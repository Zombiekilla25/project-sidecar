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

## Current status — December 13, 2026

### Latest development highlights — December 8–13

| Development area | Verified progress | Remaining qualification |
| --- | --- | --- |
| **FK33 / FPGA research** | Four concurrent PCIe engines on one physical FK33 at 127.27 MHz reached **278,674.805 complete-workload diagnostic candidates/s** and **318,764.262 concurrent-range candidates/s** (32,768 evaluations; all four expected winners matched). Earlier dual-engine rate: 178,009.046 candidates/s. [Four-engine results](docs/benchmarks.md#december-10-utc--physical-four-engine-fk33-pcie-diagnostic). Earlier matched RTX 3080 + FK33: **+13.39% best**, **+9.35% pooled** over three pairs. [Matched cooperative measurements](docs/benchmarks.md#december-9-utc--physical-fk33-architecture-and-cooperative-acceleration) | [Live-job integration](docs/benchmarks.md#december-11-utc--physical-fk33-live-job-pcie-integration): 2,064,384 candidates at 223,514.045 candidates/s in an incomplete canary; five resident epochs subsequently completed 7,774,208 evaluations, submission disabled. No independent pool credit. Short workloads, not mining hashrate. Reset/disconnect recovery, remaining reset CDC findings, long-duration PCIe stability, energy, multi-GPU/fleet scaling and independent public-pool acceptance remain open. |
| **Native current-PRL CPU research** | A two-row AVX2 fold reached **174,681 offline tiles/s** on one core versus 170,848 in the matched search. Across the full local proof and acknowledgment path it reached **143,369 tiles/s** versus 140,160. A subsequent matched four-row fold reached **146,687 full-wall local settlement tiles/s** versus 143,590 (+2.16%). An earlier four-core search reached 302,246 tiles/s. [Matched workloads](docs/benchmarks.md#two-row-avx2-search-and-local-settlement) · [Prefetch and four-row follow-up](docs/benchmarks.md#december-8-utc--0310-prefetch-and-four-row-avx2-follow-up) · [167,044 tiles/s operand-generation run](docs/benchmarks.md#vectorized-current-prl-operand-generation) | Pool-accepted mining rate requires a live trial. |
| **Native current-PRL CUDA research** | Matched single-core baseline versus the same host core plus RTX 3080: 89,899 → 132,455 candidate tiles/s (**+47.34%**). [Matched CUDA benchmark](docs/benchmarks.md#december-7-utc--matched-resident-b-and-cuda-rank-folding-research) | End-to-end public-pool mining qualification. |
| **Native PRL job lifecycle** | Resident-B AVX2 local diagnostic run processed **16,257,024 tiles in 120.028 s** (135,443 tiles/s reported), with **186 matching local V5.3 acknowledgments**, 29 stale jobs fenced and zero external sends. Earlier 164-acknowledgment run preserved. A [matched resident encoder fixture](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7503866867) increased whole-path throughput from 125,101 to 130,161 tiles/s, with 16 local acknowledgments per method. [Local settlement evidence](docs/benchmarks.md#december-8-utc--resident-b-avx2-local-settlement-and-opening-cache) | Independent external pool acceptance and sustained mining measurements. |
| **Next Linux customer release** | Unsigned R6 dual-mode candidate passed two final native builds, matching all five output roles, and CPU ABI checks; two further inert runtime fixtures passed, as did the [archive-backed watchdog and explicit-restart fixture](https://github.com/Zombiekilla25/project-sidecar/issues/15#issuecomment-7496798716). [R6 milestone](https://github.com/Zombiekilla25/project-sidecar/issues/15#issuecomment-7492979973) | Actual no-device managed install/uninstall passed (22.135 s); subsequent corrected installed one-RTX-3080 offline quick/proof/uninstall **PASS** (129.121 s full wall, 200 attempts, fresh proof independently verified and corruption rejected). [Installed qualification](docs/benchmarks.md#december-13-utc--r6-installed-rtx-3080-qualification). Exact technical/source-rights review, corrected guide acceptance, signing, signed-install verification and separate publication approval remain open. No live pool claim; current signed beta unchanged. |
| **Native FP8 Testnet2 research** | Four- to eight-thread proof comparison: 20,138.55 → 41,299.12 independently credited expected work/s (**+105.07%**). [FP8 results](docs/benchmarks.md#december-67-utc--native-fp8-serial-live-proof-thread-scaling) | Replication and exact-build qualification; no independent public-pool claim. |

**December 11 offline checkpoints:** native current-PRL CUDA preparation matched eight host-side reference fixtures and compiled for SM86; enrollment and PCIe telemetry regressions passed. Separate experimental NOID RTL matched 40 reference digests, but remains unqualified on physical FK33 hardware. R6 host admission was refused at the existing swap ceiling. These are correctness and admission results, not new mining performance. [Checkpoint details](docs/benchmarks.md#december-11-utc--offline-prl-and-noid-research-checkpoints). Follow-up GPU-resident PRL preparation and stock-compatible NOID arithmetic passed additional offline checks; physical device validation and NOID fitted implementation remain pending. [Follow-up details](docs/benchmarks.md#december-11-utc--gpu-resident-prl-preparation-and-noid-arithmetic-follow-up).

**Further offline feasibility screening:** current-PRL capture scoring and PCIe diagnostics passed additional regression checks; NOID and separate Proxima standalone FK33 research passed functional controls but did not clear the performance/commercial gates. No new fitted or physical rate is claimed. [Details](docs/benchmarks.md#december-11-utc--prl-capture-scoring-and-fpga-feasibility-screening).

**December 12 UTC physical qualification:** one RTX 3080 matched all eight native current-PRL stock preparation cases and 40 captured file hashes (median synchronized preparation 0.141 ms; diagnostic capture 2.334 ms). The unsigned R6 exact stock proof passed in 56.298 s with isolated-peer acceptance and corrupted-control rejection; installation and customer runtime were pending at that checkpoint. Separate RandomX light-mode control timed out without a completed score but recorded no memory-pressure increments. FK33 PCIe remains blocked. These are correctness and diagnostic results, not a matched mining speedup. [Evidence and limits](docs/benchmarks.md#december-12-utc--physical-cuda-parity-and-r6-stock-proof).

[![Current PRL offline one-core AVX2 comparison: +55.92% distinct tile throughput](assets/native-prl-search.svg)](docs/benchmarks.md#december-7-utc--matched-avx2-full-sweep-and-local-settlement)

Separate offline current-PRL research graphic; not a replacement for the native FP8 accepted-work chart.

[![One FK33 diagnostic throughput: four PCIe engines reach 278,675 complete-workload candidates/s](assets/fk33-pcie-scaling-2026-12-10.svg)](docs/benchmarks.md#december-10-utc--physical-four-engine-fk33-pcie-diagnostic)

Standalone FPGA diagnostic progression; workloads, clocks and durations differ. No pool-accepted mining rate or matched speedup is implied.

[![Physical FPGA research: 2.21× core throughput and +9.35% pooled matched cooperative acceleration](assets/fk33-physical-progress-2026-12-09.svg)](docs/benchmarks.md#december-9-utc--physical-fk33-architecture-and-cooperative-acceleration)

These results represent separate experiments, not cumulative gains. A manual one-card FPGA diagnostic does not establish vendor-supported fitted-revision qualification or fleet compatibility. FPGA diagnostic tickets/s, native current-PRL tile rates, private FP8 credited work and external-miner TH/s are different measurements.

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
| [Linux beta — #15](https://github.com/Zombiekilla25/project-sidecar/issues/15) | Source-only beta published; installation feedback and broader qualification remain tracked. [Unsigned R6 two-build and CPU ABI milestone](https://github.com/Zombiekilla25/project-sidecar/issues/15#issuecomment-7487542977) passed; clean-user install/uninstall subsequently passed; installed runtime and rights/sign-off remain open. | Beta feedback |
| [Mining performance — #12](https://github.com/Zombiekilla25/project-sidecar/issues/12) | One RTX 3080/i9-9900K measured **21,081.40 effective FP8 H/s** over 1,815.49 s including drain, with **37 independently recorded private-Testnet2 accepts**. A subsequent [live serial A/B](https://github.com/Zombiekilla25/project-sidecar/issues/12#issuecomment-7463244427) measured 28,544.10 versus 26,652.70 eligible-ticket H/s (hard cancel versus bounded discard), and 20,388.67 versus 20,169.63 target-weighted accepted work/s; keep hard cancel as default. The separate offline resident-prover comparison measured +15.44% verified certificates/min. [Merged GPU lookahead comparison #75](https://github.com/Zombiekilla25/project-sidecar/pull/75) raised eligible normalized work/s from 21,864.69 to 41,360.79 (+89.17%) but reduced independently credited expected work/s from 20,138.55 to 18,130.77 (−9.97%); the serial default remains. A [matched offline CPU trial](https://github.com/Zombiekilla25/project-sidecar/issues/12#issuecomment-7467182061) with one Core i9-9900K increased verified proofs/min from 1.163 to 1.551 (+33.43%) when moving from four to six threads; three distinct witnesses passed independent verification in each arm. The [live serial proof-thread comparison](https://github.com/Zombiekilla25/project-sidecar/issues/12#issuecomment-7468392905) measured **20,138.55 → 28,514.25 independently credited expected work/s (+41.59%)**, 35 versus 49 credits with 30-minute scoring plus drain per arm, one RTX 3080 and i9-9900K. One window each; reverse-order replication and shipping-default qualification pending. A separate eight-thread offline trial measured 1.8104 verified proofs/min; the [live eight-thread research follow-up](https://github.com/Zombiekilla25/project-sidecar/issues/12#issuecomment-7469006689) measured **41,299.12 credited expected work/s**, 71 accepts and one reject over 1,802.68 s (+44.84% versus six threads, +105.07% versus four); exact build reconciliation and replication pending; [campaign cleanup confirmed and reverse-order trial stopped without a score](https://github.com/Zombiekilla25/project-sidecar/issues/12#issuecomment-7469547102). Ledger update [#79](https://github.com/Zombiekilla25/project-sidecar/pull/79) is under review. [Hardware ledger](docs/hardware/README.md) · [Submission accounting and proof timing](docs/milestones/2026-12-06-testnet2-accounting.md). | Post-beta optimization |
| [Current PRL mainnet — #49](https://github.com/Zombiekilla25/project-sidecar/issues/49) | [Completed 30-minute baseline](https://github.com/Zombiekilla25/project-sidecar/pull/59): one RTX 3080 at 220 W cap, 109.00 TH/s miner-reported, 209.66 W mean board draw, 69 °C peak, 17/0/0 backend accept/reject/stale acknowledgments. Pool-side confirmation unavailable. [Merged hardware ledger #72](https://github.com/Zombiekilla25/project-sidecar/pull/72) also records one healthy RTX 3060 Ti 8 GiB on Ubuntu 22.04.5: 72.518 TH/s over 1,780.511 s of rate coverage in a 30-minute scored window after 5-minute warmup, 20 backend accepts, 183.69 W mean board draw, 70 °C peak at its existing 200 W limit. Independent pool data and reject/stale deltas unavailable. A separate RTX 3060 8 GiB completed 30 minutes of current PRL at its existing 170 W cap: 54.437 TH/s over 1,780.614 s rate coverage, 145.84 W mean board draw, 61 °C peak, nine backend accepts; independent pool rate and reject/stale deltas unavailable ([merged ledger PR #76](https://github.com/Zombiekilla25/project-sidecar/pull/76)). A separate [RTX 3060 12 GiB retest](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7465664147) completed 30 minutes with SRBMiner 3.9.3 at the existing 170 W cap: 55.235 TH/s over 1,740.612 s of rate coverage, 156.25 W mean board draw, 72 °C peak and seven backend accepts; independent pool statistics and reject/stale deltas unavailable. A separate [RTX 3070 8 GiB retest](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7466238503) completed 30 minutes at the existing 220 W cap: 66.746 TH/s over 1,770.537 s of rate coverage, 80.17 W mean board draw, 52 °C peak and 13 backend accepts; independent pool and reject/stale counts unavailable. The earlier RTX 3060 12 GiB (55.100 TH/s) and RTX 3070 (66.800 TH/s) SRBMiner 3.9.0 runs stopped early on the progress watchdog and remain separate partial observations. The [SRBMiner 3.9.3 development adapter](docs/prl-mainnet-srbminer.md) is merged in [PR #50](https://github.com/Zombiekilla25/project-sidecar/pull/50); an unsigned two-mode PRL1 installer candidate passed 28 focused tests with an isolated lifecycle fixture; exact native build/ABI, technical and rights qualification, and signing remain pending. [Unsigned PRL1r5 preflight and adapter candidate](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7469547530): six runner and 19 adapter tests passed; no fresh build or GPU execution. The [unsigned R6 seed capture](docs/qualification-progress.md#december-7-utc--unsigned-prl-r6-seed-capture-and-local-winner-checks) matched five normalized outputs across two Cargo homes; [Final two-build comparison and CPU ABI](https://github.com/Zombiekilla25/project-sidecar/issues/15#issuecomment-7487542977) subsequently passed; clean install/uninstall subsequently passed; installed runtime and rights gates remain open. Separate [offline native current-PRL CUDA research](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7486025657) measured 89,899 → 132,455 candidate tiles/s (+47.34%) on one host core versus the same core plus one RTX 3080, including initialization and transfers; not a mining hashrate. A [separate local diagnostic job-loop](docs/benchmarks.md#december-7-utc--native-current-prl-local-job-loop) processed 9,369,344 tiles in 120.559 s with 129 durable local acknowledgments and zero external submissions. The signed published beta is unchanged. | Customer integration |
| [Public pools — #10](https://github.com/Zombiekilla25/project-sidecar/issues/10) | Private Testnet2 acceptance does not establish independent public-pool compatibility | Separate integration |
| [Distributed proving — #13](https://github.com/Zombiekilla25/project-sidecar/issues/13) | Protocol tests and remote pilot exist; recent off-host proof and verifier trials stopped before completion. A [stale-receipt fix](https://github.com/Zombiekilla25/project-sidecar/issues/13#issuecomment-7469554401) passed 11/11 offline tests in each of two fixture executions; native concurrent proof and cleanup remain unqualified. No matched multi-host throughput result. [Hardware ledger](docs/hardware/README.md). | Follow-on feature |
| [Native Windows — #11](https://github.com/Zombiekilla25/project-sidecar/issues/11) | RTX 5060 host ran verified x64 Python 3.12.10; native toolchain identities and an empty bounded Job Object were checked. [Native host milestone](https://github.com/Zombiekilla25/project-sidecar/issues/11#issuecomment-7461776632). Native compilation awaits the CPU-package temperature publisher and fresh allocation; install lifecycle and GPU execution remain unqualified. | Active release track |
| [FPGA accelerators — #4](https://github.com/Zombiekilla25/project-sidecar/issues/4) | [Physical four-engine PCIe milestone](docs/benchmarks.md#december-10-utc--physical-four-engine-fk33-pcie-diagnostic): 278,674.805 complete-workload diagnostic candidates/s, four concurrent rounds on one FK33; prior dual-engine rate 178,009.046. [Live-job integration](docs/benchmarks.md#december-11-utc--physical-fk33-live-job-pcie-integration): TLS job received, short physical canary incomplete, five resident epochs completed without reprogramming. Earlier [matched cooperative milestone](docs/benchmarks.md#december-9-utc--physical-fk33-architecture-and-cooperative-acceleration) demonstrated +9.35% pooled GPU/FK33 acceleration across three completed pairs. | Repeatability, reset/disconnect recovery, long-duration PCIe stability, shared multi-GPU and fleet qualification, independent pool acceptance. |

**Quantus and PRL readiness follow-up:** separate Quantus Goldilocks square RTL matched 4,291 vectors at the existing ten-stage latency with nine rather than eleven DSP-sized product expressions. No fitted/physical improvement or commercial qualification; the standalone candidate remains on hold. The native current-PRL guarded GPU parity packet support passed offline checks; unsigned R6 host admission remains blocked. [Details](docs/benchmarks.md#december-11-utc--quantus-square-datapath-and-prl-readiness).

**Guarded PRL offload and CPU readiness:** native SM86 parity adapter reached 17 offline CUDA and six enrollment tests; the one-GPU/one-FK33 asynchronous split passed eight offline controls. The modeled warm parallel offload overhead budget is 19.60 ms, not a measured speedup; physical PCIe identity and safe readback remain gated. A separate RandomX CPU benchmark carrier has a verified XMRig 6.26.0 binary and successful configuration dry run but no scored work. At that checkpoint, R6 and physical CUDA admission were refused by the unchanged occupied-swap gate. [Details](docs/benchmarks.md#december-11-utc--guarded-prl-offload-and-cpu-readiness).

**Physical PRL enrollment retest (December 12 UTC):** one RTX 3080 plus one FK33 over USB/JTAG completed the early/late joint diagnostics with matched proof/winner records and verified restoration. Late enrollment improved first native open and demonstrated overlap, but failed the end-to-end timing gate: 138,230.21 combined verified candidates/s versus 221,578.26 GPU-only. No new acceleration or pool qualification. The separate RandomX retry stopped without a valid score; improved diagnostics passed 59 offline tests. [Measured scope and limits](docs/benchmarks.md#december-12-utc--physical-prl-enrollment-retest).

**RandomX guard diagnosis and R6 readiness (December 12 UTC):** the second pool-free CPU benchmark stopped on a recorded memory-pressure window after 12.856 s, without a valid score; the existing guard remains unchanged. A separate unsigned R6 read-only host preflight passed at 69.531 MiB occupied swap, below the existing 96 MiB ceiling. Runtime admission, proof and installation remain unqualified; the attended RTX 3080 CUDA parity carrier is staged, not executed. [Details](docs/benchmarks.md#december-12-utc--randomx-guard-diagnosis-and-r6-preflight).

**R6 managed install and updated V4 witness (December 12 UTC):** unsigned R6 clean-user install/wizard and uninstall passed; one RTX 3080 matched 33,920 words and completed 200 local attempts at 279.71 fixture attempts/s. Installed proof timed out at 140 s, so end-to-end runtime failed. The same hardware-origin witness separately passed the updated plain verifier, CPU gateway wrap (83.463 s including setup), independent v1.6.2 verification (43.7 ms) and corrupted-proof refusal. One offline V4 witness qualified; no pool credit, matched speedup or new release. Full-memory RandomX stopped before dataset readiness on the unchanged guard; no score. [Evidence and limits](docs/benchmarks.md#december-12-utc--r6-managed-install-and-updated-v4-physical-witness).

**Resident CUDA crossover and CPU controls (December 12 UTC):** one RTX 3080 passed 64/64 preparation trials and four 32,768-candidate search arms with four independently verified stock proofs per arm. CUDA-resident pooled 781,502 fixed V3 candidates/s versus 281,375 for the warm host arm (2.78×); sub-second fixture scope, cold-start asymmetry, no pool work or V4 speed claim. Two-lane offline CPU tests completed checksum-matched 250K hashes: Zecnero 815.5 H/s (clean release), Monero 935.8 H/s (carrier timed out at exit prompt; release verified). Same-fixture R6 isolated 200% CPU proof control passed in 107.461 s, but the subsequent install refused frozen output before Quick; compiler input drift confirmed, exact output cause unknown. No new release or sustained mining performance. [Evidence and limits](docs/benchmarks.md#december-12-utc--resident-cuda-crossover-and-cpu-controls).

**Matched warmed CUDA and V4 profile (December 12 UTC):** one RTX 3080 completed four equally warmed fixed-stock V3 arms, each 1,572,864 candidates and 192 verified proof outcomes. Resident 816,267 vs host 276,275 candidates/s (2.95×, +195.5%); sampled board energy about 413 vs 1,098 J for equal work, not system energy. Full guarded unit 27.825 s. Separate physical local mailbox verified a stock winner after 9,984 candidates; no pool submission. V4 CPU proof profiles independently verified in 87.191/87.684 s; largest detailed leaf recursive wire Merkle 13.361 s. No measured accelerator gain in that proof path. R6 capture remains blocked on path virtualization; installed runtime unqualified. [Evidence and limits](docs/benchmarks.md#december-12-utc--matched-warmed-cuda-and-v4-proof-profile).

**Physical V4 wire Merkle qualification (December 12 UTC):** one RTX 3080 reproduced a full proof-bound stock tree in 2.379272 s from ready rows including cold initialization, transfers and differential verification, versus 13.289959 s stock CPU tree time (5.586×, 82.1% shorter at the measured stage boundaries). All 2,097,136 ordered digests and 48 sampled openings matched. Capture ingest through verification took 7.083642 s; complete GPU scope 18.703304 s. Embedded full-proof acceleration and mining throughput remain unmeasured. Native V3 local broker replay and signed-job delivery controls passed; no live pool credit. [Evidence and limits](docs/benchmarks.md#december-12-utc--physical-v4-wire-merkle-and-signed-job-replay).

**V4 in-memory proof integration (December 12 UTC):** R9 built the real in-memory stage-1 wrapper with the previously qualified SM86 CUDA Merkle tree and unchanged CPU fallback. Both matched full proofs independently verified and both corruption controls were refused. The CUDA-designated arm failed device selection (304) and ran on CPU; verification-and-negative-control wall 86.109 s stock versus 86.065 s fallback, not a GPU speedup. Corrected startup-only trace reproduced listener refusal under the unchanged carrier policy; no kernel or proof executed. Standalone 5.586× stage comparison remains separate. [Evidence and limits](docs/benchmarks.md#december-12-utc--v4-in-memory-integration-and-cpu-fallback).

**Zecnero CPU readiness and attended controls (December 12 UTC):** developer evidence matches the signed mainnet genesis to explorer captures and a pool/explorer block at height 375. Both documented payout formats parsed in network-denied miner dry runs; the attended 90-second CPU canary remains gated on owner payout authorization, not live mining qualification. R6 attended compiler smoke failed on the 16-task limit; a separate single-thread linker fixture passed at the same limit. R9 no-device isolation failed before child execution. No new GPU speedup or reproducible customer install. [Evidence and limits](docs/benchmarks.md#december-12-utc--zecnero-mainnet-intake-and-attended-smoke-controls). (Historical pre-canary checkpoint; see the subsequent update below.)

**First Zecnero PPLNS share and frozen R6 build (December 12 UTC):** one bounded two-thread CPU canary exited 0 and released after 101.335 s manager wall; a read-only exact-worker pool record independently matched a share within that interval. Local logging was empty: no qualified per-run rate, share total or payout. The pool's ten-minute 125 H/s estimate is not a scored run. Separately, the corrected R6 isolated CPU-only build exited 0 after 14 min 9 s and matched all frozen outputs. Managed install and installed runtime remain separate gates. No new release or matched mining speedup. [Evidence and limits](docs/benchmarks.md#december-12-utc--first-zecnero-pool-share-and-frozen-r6-build).

**R6 carrier diagnosis and public intake control (December 12 UTC):** two bounded user-manager mount controls refused before execution (226); the frozen build is retained, and a separate CPU-only ABI carrier is staged, not run. Zecnero's public-only signed-identity and fresh pool evidence gate passed (14 software tests, no payout access or mining authorization). Four retained V4 proof records put combined auxiliary and trace LDE/leaf work at 18.317–18.752 s; this is profiling, not a new accelerator result. [Evidence and limits](docs/benchmarks.md#december-12-utc--r6-carrier-diagnosis-and-public-intake-control).

**R6 CPU ABI and NOID mapping (December 12 UTC):** exact frozen R6 worker passed stock validate-only ABI and wrong-digest rejection in 10.376 s; no search/proof ran. Separate internal system-manager supervisor patch passed five tests, not a qualified install. Experimental NOID FK33-targeted generic mapping rejected both resident and banked candidates: banked FFs fell 64.60% but logic LUTs rose 3.24% at unchanged simulated 273 clocks/nonce, reducing modeled attempts/s/LUT by 3.14%. Baseline retained; no new FPGA timing or physical rate. Native CUDA isolation diagnosis and Zecnero shutdown telemetry advanced without a new mining run. [Evidence and limits](docs/benchmarks.md#december-12-utc--r6-cpu-abi-and-noid-mapped-density).

**Zecnero live CPU follow-up (December 12 UTC):** corrected two-thread canary logged 830.9 H/s (10-second sample), 1 protocol acceptance and 0 rejects; independent pool worker activity corroborated. A subsequent intended 600 s run stopped after 119.351 s on host direct reclaim (+575 pages), with 7 protocol acceptances, 0 observed rejects and a final 979.0 H/s 10-second sample. Both released; payout credit and sustained qualification remain unverified. No matched performance gain. [Evidence and limits](docs/benchmarks.md#december-12-utc--zecnero-live-canary-and-sustained-guard-stop).

**Cooperative PRL audit and R6 successor (December 13 UTC):** four retained matched GPU-only/GPU+FPGA pairs independently audited, equal 1,310,720 candidates and 160 stock-verified proofs per mode. +9.58% useful-window throughput (7.389 vs 6.744 s), but total custody/recovery/evidence wall 52.484 vs 416.910 s; no sustained or end-to-end mining gain, combined energy unknown. Unsigned R6 successor reproducibility pair and CPU ABI passed; build-free import/uninstall passed disposable fixture, actual managed install and installed GPU runtime were pending at that checkpoint. [Evidence and limits](docs/benchmarks.md#december-13-utc--cooperative-prl-audit-and-r6-successor).

**R6 managed installation and offline accelerator controls (December 13 UTC):** the exact unsigned R6 successor passed actual no-device managed install, stock preflight, help and uninstall (22.135 s, clean release). A separate installed RTX 3080 attempt stopped at toolchain CHECK before quick/proof; the scoped fix passed six install tests; installed GPU runtime remained unqualified at that checkpoint. Offline V4 CPU ABI parity and cooperative PRL epoch/crossover controls advanced; no new GPU/FPGA acceleration or pool credit. [Evidence and limits](docs/benchmarks.md#december-13-utc--r6-managed-installation-and-offline-accelerator-controls).

**R6 installed RTX 3080 qualification (December 13 UTC):** exact unsigned successor passed the corrected actual managed installed offline quick, independent fresh wrapped-proof verification, corrupted-control refusal, uninstall and resource release; 200 attempts in 0.715 s search, 129.121 s full invocation. Nine package tests passed; reviewer ready for separate release review, not release approval. No new live mining, system-power measurement, signing or publication. [Evidence and limits](docs/benchmarks.md#december-13-utc--r6-installed-rtx-3080-qualification).

**RandomX host crossover and fused CUDA compile (December 13 UTC):** stock-digest-checked two-core CPU baseline 924.0/939.6 H/s; two simulated FK33 loads 914.7/931.8 H/s (1.01%/0.83% displacement), six 10 s arms, full 84.442 s. Conditional combined 1,189.12–1,206.25 H/s is a model, not physical FPGA performance. Paired native scheduler rejected on higher CPU cost per timely slot. Fused SM86 LDE/leaf compile-only passed; no GPU execution or new proof acceleration. [Evidence and limits](docs/benchmarks.md#december-13-utc--randomx-host-crossover-and-fused-cuda-compile).

**RandomX arithmetic and finite-memory gate (December 13 UTC):** matched host RTL simulations and generic Yosys mapping qualified a packed divide/square-root ring (II 11 versus 55 serial; 1.57× ideal issue per mapped LUT). A further radix-4 simulation halved transfer latency to 28 clocks, II 10. However, finite stock-trace HBM replay with host/link/init costs reached only 145.69–145.71 modeled H/s at assumed 60-clock HBM latency; even the best uncharged case (147.70) misses the 160.08 H/s/card design gate. No fitted radix-4 or physical FPGA performance. Paired split/fused SM86 comparator compiled and scorer controls passed, but GPU execution remains held. [Evidence and limits](docs/benchmarks.md#december-13-utc--randomx-arithmetic-and-finite-memory-gate).

**RandomX mapped resource gate and CUDA isolation (December 13 UTC):** matched generic radix-4 map uses 6,346 LUT vs 7,249 for radix-2, with simulated II 10 vs 11 (+25.65% ideal issue/LUT at equal clock). Causal replay models 147.981 H/s/card at assumed 60-clock HBM latency; eight-controller map plus three arithmetic rings gives a partial 41,465 LUT / 22,518 FF subtotal. Physical aperture is short and separate hot-bank inference failed before primitive verification; full fit, routed timing, actual power and FPGA throughput unqualified. Read-only CUDA isolation diagnostic passed; cleanup and device admission remain pending, new indexer ELF held after static acceptance failure. No new comparable mining result. [Evidence and limits](docs/benchmarks.md#december-13-utc--randomx-mapped-resource-gate-and-cuda-isolation).


**RandomX vendor bank and stock VM context (December 13 UTC):** corrected one-bank 19-URAM288 netlist passed unchanged vendor simulation (21 pages, 42 boundary rows, 168 masked updates); wrapper postflight exit 127 retained and independently checked. Eight-bank budget is projected; physical-netlist context attempt stopped on I/O pressure with no verdict. Offline stock-derived integer and packed FP context progression passed, including two live stock rounding transitions in simulation, cancel correction and 688-vector regression. Packed add/sub matched 2,120 SSE2 words, three simulated clocks / II 1. No new fitted frequency, physical FPGA rate or energy. CUDA residual cleanup completed; full isolation and physical comparison remain pending. [Evidence and limits](docs/benchmarks.md#december-13-utc--randomx-vendor-bank-and-stock-vm-context).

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
