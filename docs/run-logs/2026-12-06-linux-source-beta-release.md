# First Linux source beta publication

**Published:** December 6, 2026, at 07:01:04 AM Eastern (`2026-12-06T12:01:04Z`)  
**Release:** [Project Sidecar Linux source beta · 1.3.6-rc6i-r3g2](https://github.com/Zombiekilla25/project-sidecar/releases/tag/1.3.6-rc6i-r3g2-linux-alpha-source-candidate)  
**Status:** Public GitHub prerelease; eight release assets uploaded.

## Release identity and verification

| Field | Recorded value |
| --- | --- |
| Release/tag | `1.3.6-rc6i-r3g2-linux-alpha-source-candidate` |
| Tag target commit | `6b15391966dc49811fa8777efe31dc891c50a2cf` |
| Archive SHA-256 | `6db8ec9d887ac5e9f7bd629e406c9f630350b0475da6c0044c1b010177d5879b` |
| Signed index SHA-256 | `e39fe63d9242063a531299ed29bd3bf5e0df6783fc171d7312fe83b2d5b8495d` |
| Detached signature SHA-256 | `58384a952a06d8b6297fda5c0ca343a5794d74540483ca983db8798022cbc6ab` |
| Public checksum-list SHA-256 | `04793bee6746d89be6717ab3c5a1c5461f729819b0e19b0d8eb6f02641b8cc0a` |
| Index sequence | `2` |
| V3 verification result | `PASS_DETACHED_INDEX_V3_VERIFICATION` |
| Technical / redistribution decisions | `QUALIFIED` / `CLEARED_FOR_SOURCE_ONLY` |

The owner signed the exact sequence-2 index offline, completed the full V3 verifier, checked the finalized public checksum list, and performed the publication command. A subsequent GitHub API read confirmed public repository visibility, a non-draft prerelease, the reviewed tag target, exactly eight assets in uploaded state, and every server-reported SHA-256 matching the approved final package. This is a comparison of published asset metadata with the finalized identities; it is not a fresh hardware qualification.

The [repository verification notice](../release-verification.md) contains all eight hashes, the policy digest and signing fingerprint. It is separate from the download assets and shares the same GitHub account and hosting.

## Scope retained at publication

This is a Testnet2 source distribution for Ubuntu 24.04 x86-64 under the pinned toolchain. R4 supplies the documented native-build, clean-install, RTX 3080 offline fixture, proof-verification and managed-removal observations. The sanitized distribution changes one audit test and its outer checksum records, with explicit maintainer acceptance of R4 evidence for unchanged components. No fresh physical run of the sanitized archive is claimed.

The single offline fixture measured 279.63 attempts/s and a 58.8592-second complete proof phase, with no pool submissions. Publication does not establish sustained mining hashrate, public-pool acceptance, profitability, whole-system efficiency or additional hardware/platform support.

## Next work

- Gather beta installation and usability feedback through [Linux beta issue #15](https://github.com/Zombiekilla25/project-sidecar/issues/15).
- Continue measured performance work and truthful accounting in [issue #12](https://github.com/Zombiekilla25/project-sidecar/issues/12).
- Keep additional GPU, Windows, FPGA and distributed-proving qualification separate from this release.
- Renew the signed verification index before `2026-12-13T11:23:57Z` (December 13 at 6:23:57 AM Eastern) for continued release verification. This expiry does not by itself establish an already-installed software shutdown behavior.

Use the release's [installation and verification guide](https://github.com/Zombiekilla25/project-sidecar/releases/download/1.3.6-rc6i-r3g2-linux-alpha-source-candidate/INSTALL_LINUX_V3.md) and named source-archive asset. The automatically generated GitHub repository snapshots are not the installer archive.
