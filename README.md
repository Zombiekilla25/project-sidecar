<p align="center">
  <img src="assets/project-sidecar-logo.png" alt="Project Sidecar" width="512">
</p>

# Project Sidecar

**Giving your hardware a new lease on life.**

Project Sidecar is developing software to help existing hardware work better together, starting with a Linux miner for Pearl (PRL) FP8 Testnet2 on NVIDIA RTX 30-series graphics cards, with CPU-assisted proving. Our longer-term goal is to combine CPUs, GPUs and available memory across computers, with optional FPGA acceleration.

## Current status — December 5, 2026

**The first Linux beta is undergoing release qualification. A public miner download is not available yet.**

Clean-user installation testing exposed a build reproducibility issue: changing Rust's Cargo dependency directory changes some generated executables, causing the installer's integrity checks to reject them. A completed diagnostic reproduced the mismatch and identified dependency paths embedded in the Rust outputs.

The next step is to qualify a targeted path-remapping correction and verify matching builds across different Cargo directories. The corrected package must then pass fresh installation and lifecycle checks and focused final review. **The correction has not yet passed qualification.**

Earlier internal candidates passed substantial correctness, private Testnet2 and installation tests. Those results remain evidence for the exact artifacts tested; they do not establish that the corrected public package is ready. Read the [December 5 diagnostic summary](docs/run-logs/2026-12-05-linux-beta-reproducibility.md) and follow [the Linux beta milestone](https://github.com/Zombiekilla25/project-sidecar/issues/15).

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

This checklist applies to the corrected release candidate. Historical passes are preserved in the development record.

- [ ] Qualify the Cargo-path correction with matching required build outputs under different Cargo directories.
- [ ] Complete the corrected package's fresh-user installation, setup, lifecycle and removal checks.
- [ ] Review the exact corrected package and the applicability of its correctness, private Testnet2 and recovery evidence; rerun checks affected by the change.
- [ ] Confirm that the final package's license notices, release metadata and signing requirements are satisfied.
- [ ] Publish the approved, qualified artifact with installation instructions, checksums, supported GPU models and known limitations.

A public-pool result, a new performance record or completion of every research milestone is not required to close the initial beta milestone.

## Why Project Sidecar?

Our long-term proposal is to let separate computers and accelerators cooperate, so search work can continue while another system handles proving. The illustration below shows that proposed architecture; those distributed proving and FPGA capabilities are not part of the current beta.

![Concept illustration of distributed mining: an Octominer GPU rig searches while separate computers and an FPGA are proposed to handle proving. The lower panel compares measured one-GPU and three-GPU private Testnet2 runs on one rig; it is not a measurement of distributed proving.](assets/sidecar-distributed-mining.png)

*The architecture is a proposal, not a shipped feature. The measured panel reports private Testnet2 results from one versus three GPUs on a single rig (18 versus 21 accepted shares and about 14,180 versus 16,492 difficulty-weighted work units per second). It does not measure cross-computer proving, FPGA acceleration, public-pool mining, or the proposed architecture as a whole.*

## Six active workstreams

These are the six open development milestones. **The Linux beta is the current release priority; the other five are separate integration, optimization or platform work.**

| Workstream | Current position | Priority |
| --- | --- | --- |
| [Linux beta — #15](https://github.com/Zombiekilla25/project-sidecar/issues/15) | Clean-user build mismatch reproduced; path correction and corrected-package qualification remain open | Release first |
| [Mining performance — #12](https://github.com/Zombiekilla25/project-sidecar/issues/12) | Bounded measurements and comparison results exist; further improvements need matched end-to-end evidence | Optimize after the release blocker |
| [Public pools — #10](https://github.com/Zombiekilla25/project-sidecar/issues/10) | Private Testnet2 acceptance does not establish independent public-pool compatibility | Separate integration |
| [Distributed proving — #13](https://github.com/Zombiekilla25/project-sidecar/issues/13) | Protocol tests, single-host proof baselines and a remote pilot exist; matched multi-host throughput remains unqualified | Follow-on feature |
| [Native Windows — #11](https://github.com/Zombiekilla25/project-sidecar/issues/11) | Native runtime, installer and physical GPU qualification remain open | Follow-on platform |
| [FPGA accelerators — #4](https://github.com/Zombiekilla25/project-sidecar/issues/4) | Offline arithmetic, RTL and routed component milestones exist; physical acceleration and complete mining benefit remain unqualified | Separate research |

## Development record

The homepage summarizes current readiness. Detailed measurements, earlier candidate checklists and dated engineering results are retained in the history:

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
