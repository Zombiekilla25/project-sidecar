# Linux beta corrected-candidate qualification summary

**Date:** December 6, 2026  
**Status:** Exact internal R4 archive passed the documented build and installed offline qualification; no public release is available. A later test-only sanitization successor is separate and is not covered by this qualification.

**Qualified artifact:** R4 archive SHA-256 `467b6f0504b514716105d3b66169000735198bf08497c3ec183e51edfbf80e00`. **Platform:** Ubuntu 24.04 x86-64, one NVIDIA RTX 3080. Device-specific identifiers are omitted.

## Result

The Cargo-path reproducibility correction passed an independent two-root build comparison using distinct Cargo homes. All five normalized output roles matched. CPU ABI positive and negative controls passed. A fresh clean-user install and setup completed; installed check/config/status passed. The installed offline quick run completed its arithmetic comparison, fixture search, fresh proof, independent verification, and corrupted-proof rejection. A managed uninstall/postflight then ran separately and passed.

| Gate | Result |
| --- | --- |
| Two-root native build comparison | PASS; five normalized outputs matched |
| CPU ABI controls | PASS; valid input accepted, wrong digest rejected |
| Clean-user installation and setup | PASS |
| Installed arithmetic fixture | 33,920/33,920 words matched |
| Offline fixture search | 200 attempts / 0.7152 s = 279.63 attempts/s |
| Cold setup and proving combined | 48.4086 s |
| Independent verification | 9.6465 s; included within complete proof-phase window |
| Complete proof phase | 58.8592 s, including wrapper/receipt overhead |
| Corrupted-proof negative control | Rejected |
| Service quick observation window | 60.889 s |
| Managed uninstall | PASS; configuration preserved and managed payload removed |
| Pool submission | None; this was offline |

## Performance interpretation

The observed search rate is for a 200-attempt fixture, not a sustained mining interval. The 48.4086-second measurement combines cold setup and proving. The 58.8592-second complete proof-phase timer includes wrapper/receipt overhead; independent verification takes 9.6465 seconds within that phase window, so those times must not be added as independent stages. The 60.889-second figure is the service quick observation window. The run submitted no pool work, so accepted/rejected share rates are inapplicable. It does not establish effective H/s, sustained GPU efficiency, commercial-pool compatibility, profitability, or support for another GPU model. No whole-system power measurement is claimed.

## Release state and remaining gates

The package remains internal and unavailable as a public download. Public-asset sanitization implementation and focused affected-behavior/source checks have passed on separate test-only successor `6db8ec9d…`. This does not transfer R4 native-build, installation, or physical RTX 3080 receipts: those remain bound to the exact R4 archive, and no native-build or physical receipt is bound to the successor. Remaining gates are exact-artifact technical review, rights assertions and required maintainer attestations/release index, authorized production signing, full release verification, and owner publication approval. No signature or publication is implied by these results.

## Public-data handling

This summary intentionally omits device UUID/PCI identifiers, host names, local paths, process and service identifiers, authorization/receipt tokens, raw traces, wallet/pool credentials, and private signing material. The detailed execution report and its internal evidence remain in the private qualification record; this page reports only aggregate, user-relevant results.
