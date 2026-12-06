# Linux beta corrected-candidate qualification summary

**Date:** December 6, 2026  
**Status:** Exact internal candidate passed the documented build and installed offline qualification; no public release is available.

## Result

The Cargo-path reproducibility correction passed an independent two-root build comparison using distinct Cargo homes. All five normalized output roles matched. CPU ABI positive and negative controls passed. A fresh clean-user install and setup completed; installed check/config/status passed. The installed offline quick run completed its arithmetic comparison, fixture search, fresh proof, independent verification, corrupted-proof rejection, and the managed uninstall/postflight.

| Gate | Result |
| --- | --- |
| Two-root native build comparison | PASS; five normalized outputs matched |
| CPU ABI controls | PASS; valid input accepted, wrong digest rejected |
| Clean-user installation and setup | PASS |
| Installed arithmetic fixture | 33,920/33,920 words matched |
| Offline fixture search | 200 attempts / 0.7152 s = 279.63 attempts/s |
| Fresh proof and independent verification | PASS; 48.4086 s proof, 9.6465 s verification |
| Corrupted-proof negative control | Rejected |
| Complete installed quick | 60.889 s |
| Managed uninstall | PASS; configuration preserved and managed payload removed |
| Pool submission | None; this was offline |

## Performance interpretation

The observed search rate is for a 200-attempt fixture, not a sustained mining interval. The proof phase measures one proof and its independent verification. The run submitted no pool work, so accepted/rejected share rates are inapplicable. It does not establish effective H/s, sustained GPU efficiency, commercial-pool compatibility, profitability, or support for another GPU model. No whole-system power measurement is claimed.

## Release state and remaining gates

The package remains internal and unavailable as a public download. The remaining release work includes public-asset sanitization, exact-archive maintainer decisions and required attestations/release index, authorized production signing, full release verification, and owner publication approval. No signature or publication is implied by these test results.

## Public-data handling

This summary intentionally omits device UUID/PCI identifiers, host names, local paths, process and service identifiers, authorization/receipt tokens, raw traces, wallet/pool credentials, and private signing material. The detailed execution report and its internal evidence remain in the private qualification record; this page reports only aggregate, user-relevant results.
