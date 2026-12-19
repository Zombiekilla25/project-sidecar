# Release status

> [!WARNING]
> The sequence-2 release index expired on December 13, 2026. Wait for a renewed, verified index before installing. Keep signature and expiration checks enabled. See the [verification notice](docs/release-verification.md).

## December 6, 2026 · Linux source beta

See the [published prerelease](https://github.com/Zombiekilla25/project-sidecar/releases/tag/1.3.6-rc6i-r3g2-linux-alpha-source-candidate) and its [original installation and verification guide](https://github.com/Zombiekilla25/project-sidecar/releases/download/1.3.6-rc6i-r3g2-linux-alpha-source-candidate/INSTALL_LINUX_V3.md). GitHub records publication at `2026-12-06T12:01:04Z` (07:01 AM Eastern).

The published archive `6db8ec9d887ac5e9f7bd629e406c9f630350b0475da6c0044c1b010177d5879b` has affirmative maintainer technical and source-only redistribution decisions, a detached signature verified at publication, and a sequence-2 index. The final seven payload files match the public checksum list; its independently recorded SHA-256 also binds the checksum-list asset itself. See the [official verification notice](docs/release-verification.md) for the exact policy, signer and eight asset identities.

R4's two-root builds, CPU ABI, clean-user installation/setup, installed offline quick, independent proof verification, corrupted-proof rejection and managed uninstall remain evidence for that original R4 archive. The distribution candidate changes one audit test and two outer checksum records. The maintainer has accepted the documented applicability of R4 evidence to unchanged components, together with the successor's focused source and audit checks. No new native build or physical run of the sanitized archive is claimed.

The initial distribution is source-only for Ubuntu 24.04 x86-64 under the pinned toolchain, with RTX 3080 fixture qualification. One offline fixture measured 279.63 attempts/s and a 58.8592-second complete proof phase; it submitted no pool work. Sustained mining throughput, public-pool compatibility, efficiency and profitability remain unmeasured for the candidate.

The owner published the exact verified set of eight assets. A subsequent GitHub API read confirmed all eight uploads and their expected SHA-256 digests, the reviewed release tag target, and public prerelease status. The signed asset files are unchanged by this repository documentation update. The separately finalized release-note asset has SHA-256 `9104c8ba89176f81c177b12da2d8b1af6d00d22a34d72fd1870424e0c18fbb3a`; this repository status page is not that asset.

See the [publication record](docs/run-logs/2026-12-06-linux-source-beta-release.md), [current README](README.md), [qualification history](docs/run-logs/2026-12-06-linux-beta-r4-qualification.md), and [public roadmap](ROADMAP.md).

## Historical documentation milestone

The following PHK1/PHK2 notes are preserved from an earlier documentation draft. Their statuses describe that milestone, not the current Linux beta or current accelerator readiness.

### Summary

This documentation milestone records offline PHK1 diagnostic-runtime reliability work and PHK2 production-work-generation/core RTL progress. It also reports an initial PHK2 VU33P synthesis resource measurement and the resulting move toward sequential work generation.

### Qualification and limitations

The PHK1 launcher and target-host fixtures are software-qualified, but PHK1 physical protocol qualification is still open. A previous silicon tile-0 error remains unresolved, and a later fail-closed preflight blocked before FPGA programming because diagnostic evidence/attestation integration did not match the required identify-phase contract.

PHK2 production operand and core RTL checks passed within their documented offline scope, including the tested batch-64 flow. Initial PHK2 synthesis completed, but timing analysis and routing did not. No PHK2 bitstream or silicon result is claimed. Neither project has a demonstrated end-to-end acceleration result.

### Package contents

This update contains public-safe status and milestone documentation only. It contains no FPGA images, raw hardware traces, private evidence bundles, credentials, or private runtime binaries.
