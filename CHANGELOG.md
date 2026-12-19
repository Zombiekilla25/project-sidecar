# Changelog

Project changes are recorded here when prepared for public release. This file does not itself announce a published release.

## December 19, 2026 · Project updates

- Published a [roadmap](ROADMAP.md) covering the seven development tracks. Public issues now focus on bug reports and feature requests.
- Checked GitHub’s metadata for all eight release assets against the [verification record](docs/release-verification.md). The recorded checksums match. The signed index expired on December 13 and still requires renewal.
- Documented [ZMR digest routing results](docs/benchmarks.md#december-19-utc--randomxzmr-routed-digest-leaf-diagnostic) for an individual component.

## December 6, 2026 · Linux source beta

- Published the first [Pearl FP8 Testnet2 source beta](docs/run-logs/2026-12-06-linux-source-beta-release.md) for Ubuntu 24.04 x86-64.

## Unreleased — 2026-12-05

- Add the [retained RTX 3080 performance baseline and hashrate methodology](docs/benchmarks.md), clearly separating historical observations, validated unit definitions and the pending corrected-beta measurement.

- Record the [completed clean-user build diagnostic](docs/run-logs/2026-12-05-linux-beta-reproducibility.md): Cargo-directory path dependence affects Rust outputs; the targeted correction and corrected-package qualification remain open.
- Put current Linux beta readiness and the six development workstreams at the top of the README, with precise GPU/CPU and platform scope.
- Preserve the [previous homepage and dated measurements](docs/milestones/2026-12-04-readme-history.md) as historical evidence rather than mixing old candidate checklists with current release status.
- Align the roadmap and release-status page with the current beta milestone. This documentation update does not publish a miner release.

## Unreleased — 2026-11-14

- Publish a [dated FK0957 offline integration milestone](docs/run-logs/2026-11-14-fk0957-integration.md), summarizing operations acceptance, independent audits, installer hardening, and the remaining production-authorization gates.
- Record the remaining Git synchronization, controller/CLI integration, manifest-tooling, and hard-kill staging-cleanup blockers. No production-ready or live-deployment claim is made.
- Establish a verified daily GitHub milestone-publication rule: a local commit is not considered published until its remote SHA and URL have been checked.

## Unreleased — 2026-11-12

- Record PHK1 diagnostic launcher, Evidence-v2 capture, bounded transport, fail-closed target/peer controls, rollback modeling, and the completed 72-hour offline reliability campaign.
- Clarify that PHK1 physical protocol qualification remains incomplete and that the current identify-phase evidence/attestation preflight mismatch blocks a live canary before programming.
- Record PHK2 production-capture recovery, CPU golden-model work, offline core RTL qualification, and batch-64 exactness within the tested scope.
- Publish the initial PHK2 VU33P synthesis resource baseline and its limits: timing and routing were not established, and the result motivates sequential work generation.
- Update the architecture roadmap and explicitly separate offline qualification, synthesis, routing, and silicon qualification.
- Add the PHK2 fail-closed pre-live physical-qualification control path, including explicit separation of owner-approved physical limits from offline software qualification.
- Add a single-target descriptor identity observer/backend with source/hash pinning, peer-device refusal, no descriptor-path programming/reset/JTAG capability, and local-only evidence signing.
- Harden remote acquisition with pinned SSH host authentication, replay/nonce checks, symlink/hardlink refusal, atomic evidence output, and independent adversarial regression coverage.
- Record the first live descriptor preflight stopping safely before device access when no suitable remote checkout was present.
- Add a no-checkout ephemeral remote collector/bundle mode; independent audit remains in progress, so no live descriptor result or silicon qualification is claimed.
