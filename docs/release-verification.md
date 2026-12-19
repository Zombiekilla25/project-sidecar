# Project Sidecar release verification

> [!WARNING]
> **Verification expired.** The following values document the December 6 release. Wait for a renewed signed index before installing. Keep all verification checks enabled.

**Published:** December 6, 2026  
**Maintainer:** `Zombiekilla25`  
**Official release location:** https://github.com/Zombiekilla25/project-sidecar/releases

This owner-designated repository notice publishes the V3 trust-policy digest, signing fingerprint and finalized candidate checksums separately from the release downloads. The source-only beta passed full detached-index V3 verification and was published at `2026-12-06T12:01:04Z`. **[View the original prerelease](https://github.com/Zombiekilla25/project-sidecar/releases/tag/1.3.6-rc6i-r3g2-linux-alpha-source-candidate).** GitHub reports all eight listed assets uploaded with matching digests.

## Trust policy and signing identity

| Value | Expected identity |
| --- | --- |
| Trust-policy file | `release-trust-policy-v3.json` |
| Trust-policy SHA-256 | `a87c8b5944c33883da10b04d8e9ad09dca394c74fbed897e085cedf0d30ebb61` |
| Maintainer | `Zombiekilla25` |
| OpenPGP signing-key fingerprint | `B110B00FE15D32D02E58557BBD6B04D03FE62090` |
| Public-keyring SHA-256 | `4c6b9bd98b89876cc37fe364eaf8256636dda6311e8aacf9281b5110418453c2` |

Use this reference only through a repository identity you trust. It is published separately from the release assets, but the notice and downloads share GitHub hosting and the same account. It is not an independent announcement outside GitHub.

## Published source beta

- **Release/tag:** `1.3.6-rc6i-r3g2-linux-alpha-source-candidate`
- **Release sequence:** `2`
- **Source manifest SHA-256:** `9abc5a515855e94bd1a781f0c47d6aa3de4aff0c1af176f4069f2109d48d8369`
- **Index created:** `2026-12-06T11:23:57Z`
- **Index expires:** `2026-12-13T11:23:57Z` (December 13, 2026, at 6:23:57 AM Eastern).
- **Technical decision:** `QUALIFIED`, retaining the documented evidence limitations.
- **Redistribution decision:** `CLEARED_FOR_SOURCE_ONLY`, with no unresolved exceptions in the maintainer's record and no native payloads included.
- **Verification at publication:** `PASS_DETACHED_INDEX_V3_VERIFICATION`.

Publication was a separate owner action after signature verification. The signed index retains its original `publication_authorized: false` field; the subsequent publication event did not modify those signed bytes.

**December 13, 2026 status:** The published sequence-2 verification index expired at the time above. The original published assets retain their recorded digests; continued current release verification requires a separately authorized renewed index and signature. This notice does not claim that already-installed software stops at expiry. No renewed index, signature or replacement release is published as part of this documentation update.

### Exact public assets

| Asset | SHA-256 |
| --- | --- |
| `sidecar-1.3.6-rc6i-r3g2-v3-source.tar.gz` | `6db8ec9d887ac5e9f7bd629e406c9f630350b0475da6c0044c1b010177d5879b` |
| `sidecar-v3-index.json` | `e39fe63d9242063a531299ed29bd3bf5e0df6783fc171d7312fe83b2d5b8495d` |
| `sidecar-v3-index.json.sig` | `58384a952a06d8b6297fda5c0ca343a5794d74540483ca983db8798022cbc6ab` |
| `release-trust-policy-v3.json` | `a87c8b5944c33883da10b04d8e9ad09dca394c74fbed897e085cedf0d30ebb61` |
| `release-signing-keys.gpg` | `4c6b9bd98b89876cc37fe364eaf8256636dda6311e8aacf9281b5110418453c2` |
| `INSTALL_LINUX_V3.md` | `e23822bf28ee2a6fccf4297d687f4fed149b09334e641c31fc68e216facff0af` |
| `RELEASE_NOTES.md` | `9104c8ba89176f81c177b12da2d8b1af6d00d22a34d72fd1870424e0c18fbb3a` |
| `PUBLIC_ASSET_SHA256SUMS` | `04793bee6746d89be6717ab3c5a1c5461f729819b0e19b0d8eb6f02641b8cc0a` |

The checksum list contains the seven other asset hashes. Its own hash is recorded above rather than included recursively in itself.

Use the explicitly named source-archive asset and the accompanying [`INSTALL_LINUX_V3.md` instructions](https://github.com/Zombiekilla25/project-sidecar/releases/download/1.3.6-rc6i-r3g2-linux-alpha-source-candidate/INSTALL_LINUX_V3.md). GitHub's automatically generated repository source snapshots are not the installer source archive. The repository's root `RELEASE_NOTES.md` is a status page; the release asset with that name is the separate, hash-pinned candidate note listed above.

## Qualification scope

The original R4 archive `467b6f0504b514716105d3b66169000735198bf08497c3ec183e51edfbf80e00` received the native-build and physical qualification. The distribution candidate replaces one public-payload audit test with synthetic inputs and updates two outer checksum records; its build inputs, installer, benchmark, verifier, fixtures and license bytes match R4. The maintainer's technical decision accepts that evidence for unchanged components together with the successor's focused checks. No fresh native build or physical run of the sanitized archive is claimed.

The tested workflow used Ubuntu 24.04 x86-64, an i9-9900K and one RTX 3080 under the pinned toolchain. The single installed offline fixture measured 200 search attempts in 0.7152 seconds and a 58.8592-second complete proof phase. It made zero pool submissions. These observations do not establish sustained mining hashrate, public-pool acceptance, whole-system efficiency, profitability, or qualification of additional GPUs, operating systems, FPGA acceleration or distributed proving.
