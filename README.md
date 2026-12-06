<p align="center">
  <img src="assets/project-sidecar-logo.png" alt="Project Sidecar" width="512">
</p>

# Project Sidecar

**Giving your hardware a new lease on life.**

Project Sidecar is developing software to help existing hardware work better together, starting with a Linux miner for Pearl (PRL) FP8 Testnet2 on NVIDIA RTX 30-series graphics cards, with CPU-assisted proving. Our longer-term goal is to combine CPUs, GPUs and available memory across computers, with optional FPGA acceleration.

## Current status — December 6, 2026

**The exact R4 Linux beta archive passed its two-root source build, clean-user installation, installed offline quick, proof verification, and separate managed uninstall. It remains internal; no public miner download is available.**

The R4 Cargo-path correction was validated with two independent build roots using distinct Cargo homes. All five normalized outputs matched, and CPU ABI positive/negative controls passed. The same R4 archive passed clean-user install/setup, installed check/config/status, and its offline quick run matched 33,920/33,920 arithmetic words, completed 200 fixture attempts at 279.63 attempts/s, and produced one certificate accepted by a fresh independent verifier; a corrupted-proof control was rejected. The 60.889-second measurement is the service quick observation window. Managed uninstall passed as a separate subsequent step. The dated report pins the exact R4 archive. Separate test-only successor `6db8ec9d…` passed affected-behavior/source checks, but has no native-build or physical receipt and is not release-qualified.

These R4 results are bounded offline fixture results on one RTX 3080 and apply only to that exact archive. The quick run submitted no pool work and does not establish sustained mining throughput, public-pool compatibility, profitability, or support for another GPU model. Public-asset sanitization implementation and focused affected-behavior/source checks passed on separate test-only successor `6db8ec9d…`. R4 native-build, installation and physical-device receipts remain bound to the exact R4 archive; the successor has no native-build or physical receipt. Exact-artifact technical review, rights assertions/release index, signing/full verification and owner publication approval remain open. See the [December 6 qualification summary](docs/run-logs/2026-12-06-linux-beta-r4-qualification.md), [performance notes](docs/benchmarks.md), and [Linux beta milestone](https://github.com/Zombiekilla25/project-sidecar/issues/15).

## Planned first beta

| Area | Initial scope |
| --- | --- |
| Operating system | Ubuntu 24.04 x86-64, with the documented NVIDIA driver, CUDA and build toolchain |
| GPU mining | Individually qualified NVIDIA RTX 30-series models; qualification of one model does not qualify the whole family |
| CPU role | CPU-assisted proof generation for the GPU mining path; standalone CPU-only mining is separate work |
| Setup and removal | Configuration, useful logs/status, start/stop, recovery, rollback and clean uninstall must work through the actual package |
| Network | Pearl FP8 Testnet2; independent public-pool compatibility is tracked separately |
| Cost | Intended to be free to use with no developer fee; Testnet2 does not provide production mining earnings |

Windows, HiveOS, RabidOS, AMD, distributed proving and FPGA acceleration are follow-on targets. They are not prerequisites for the initial Linux beta.

### What remains before a download

This checklist applies to the exact R4 archive. The separate test-only sanitization successor is not qualified by these results. Historical passes are preserved in the development record.

- [x] Qualify the R4 Cargo-path correction with matching outputs from two build roots and CPU ABI positive/negative controls.
- [x] Complete the R4 archive's clean-user installation, setup, installed quick check and separate managed uninstall.
- [x] Independently verify the R4 quick-run proof and reject its corrupted-proof control.
- [x] Complete public-asset sanitization implementation and focused affected-behavior/source checks on test-only successor `6db8ec9d…`.
- [ ] Complete exact-artifact technical review, including determining/closing native-build and physical evidence applicability for the selected artifact, plus rights assertions and release index.
- [ ] Complete authorized production signing and full release verification.
- [ ] Obtain final owner publication approval before publishing any artifact.

A public-pool result, a new performance record or completion of every research milestone is not required to close the initial beta milestone.

## Why Project Sidecar?

Our long-term proposal is to let separate computers and accelerators cooperate, so search work can continue while another system handles proving. The illustration below shows that proposed architecture; those distributed proving and FPGA capabilities are not part of the current beta.

![Concept illustration of distributed mining: an Octominer GPU rig searches while separate computers and an FPGA are proposed to handle proving. The lower panel compares measured one-GPU and three-GPU private Testnet2 runs on one rig; it is not a measurement of distributed proving.](assets/sidecar-distributed-mining.png)

*The architecture is a proposal, not a shipped feature. The measured panel reports private Testnet2 results from one versus three GPUs on a single rig (18 versus 21 accepted shares and about 14,180 versus 16,492 difficulty-weighted work units per second). It does not measure cross-computer proving, FPGA acceleration, public-pool mining, or the proposed architecture as a whole.*

## Six active workstreams

These are the six open development milestones. **The Linux beta is the current release priority; the other five are separate integration, optimization or platform work.**

| Workstream | Current position | Priority |
| --- | --- | --- |
| [Linux beta — #15](https://github.com/Zombiekilla25/project-sidecar/issues/15) | Corrected candidate passed build, installation, offline quick, proof-verification and uninstall gates; release controls remain open | Release first |
| [Mining performance — #12](https://github.com/Zombiekilla25/project-sidecar/issues/12) | A short installed offline fixture is measured; sustained mining rate and public-pool performance remain unqualified | Optimize after the release blocker |
| [Public pools — #10](https://github.com/Zombiekilla25/project-sidecar/issues/10) | Private Testnet2 acceptance does not establish independent public-pool compatibility | Separate integration |
| [Distributed proving — #13](https://github.com/Zombiekilla25/project-sidecar/issues/13) | Protocol tests, single-host proof baselines and a remote pilot exist; matched multi-host throughput remains unqualified | Follow-on feature |
| [Native Windows — #11](https://github.com/Zombiekilla25/project-sidecar/issues/11) | Native runtime, installer and physical GPU qualification remain open | Follow-on platform |
| [FPGA accelerators — #4](https://github.com/Zombiekilla25/project-sidecar/issues/4) | Offline arithmetic, RTL and routed component milestones exist; physical acceleration and complete mining benefit remain unqualified | Separate research |

## Development record

The homepage summarizes current readiness. Detailed measurements, earlier candidate checklists and dated engineering results are retained in the history:

- [December 6 — corrected Linux beta qualification](docs/run-logs/2026-12-06-linux-beta-r4-qualification.md)
- [December 5 — clean-user build reproducibility diagnosis](docs/run-logs/2026-12-05-linux-beta-reproducibility.md)
- [December 4 homepage snapshot and earlier engineering milestones](docs/milestones/2026-12-04-readme-history.md)
- [Earlier November development history](docs/milestones/2026-11-28-readme-history.md)
- [Performance measurements and hashrate methodology](docs/benchmarks.md)
- [Changelog](CHANGELOG.md)
- [Public logging and evidence policy](docs/logging.md)

Measurements must retain their original scope. Search attempts, verified proofs, accepted shares, sampled GPU energy and whole-system performance are different measurements. Private Testnet2 results do not establish public-pool compatibility or commercial mining performance.

## Longer-term direction

After the first beta, we plan to improve useful work rate and efficiency, qualify additional hardware, and develop a local-first Sidecar Hub with lightweight clients. Planned features include secure pairing, hardware discovery, monitoring and user-controlled resource scheduling across enrolled computers. Network discovery alone will not grant permission to run work.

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
