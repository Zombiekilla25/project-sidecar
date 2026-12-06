# Release status

**No public miner release is available.** The exact R4 Linux beta archive passed its two-root build, clean-user installation/setup, installed offline quick, independent proof verification, corrupted-proof rejection, and a separate managed uninstall. These R4 results do not qualify the separate test-only sanitization successor. Its sanitization implementation and focused affected-behavior/source checks passed, but no native-build or physical receipt is bound to that successor; the R4 receipts remain tied to R4. The beta remains internal pending exact-artifact technical review, rights assertions/maintainer decisions and release index, signing/full verification, and owner publication approval. See the [current README](README.md), [December 6 qualification summary](docs/run-logs/2026-12-06-linux-beta-r4-qualification.md), and [Linux beta milestone #15](https://github.com/Zombiekilla25/project-sidecar/issues/15).

Versioned release notes, supported hardware, installation instructions, checksums, and download links will accompany an approved public artifact. The offline fixture result is not sustained mining throughput or public-pool acceptance.

## Historical documentation milestone

The following PHK1/PHK2 notes are preserved from an earlier documentation draft. Their statuses describe that milestone, not the current Linux beta or current accelerator readiness.

### Summary

This documentation milestone records offline PHK1 diagnostic-runtime reliability work and PHK2 production-work-generation/core RTL progress. It also reports an initial PHK2 VU33P synthesis resource measurement and the resulting move toward sequential work generation.

### Qualification and limitations

The PHK1 launcher and target-host fixtures are software-qualified, but PHK1 physical protocol qualification is still open. A previous silicon tile-0 error remains unresolved, and a later fail-closed preflight blocked before FPGA programming because diagnostic evidence/attestation integration did not match the required identify-phase contract.

PHK2 production operand and core RTL checks passed within their documented offline scope, including the tested batch-64 flow. Initial PHK2 synthesis completed, but timing analysis and routing did not. No PHK2 bitstream or silicon result is claimed. Neither project has a demonstrated end-to-end acceleration result.

### Package contents

This update contains public-safe status and milestone documentation only. It contains no FPGA images, raw hardware traces, private evidence bundles, credentials, or private runtime binaries.
