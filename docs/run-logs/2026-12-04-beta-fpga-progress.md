# December 4, 2026 — Linux beta and FPGA qualification update

This dated note records verified results as a public-safe summary. Private logs and hardware identifiers remain in the internal evidence store.

## R3g2 installer lifecycle

- Exact archive: `8110cd5134e370d45ba86b56b0820af5d106fa30cff9c3133e0825ce012ea5cb`; source manifest: `5f66e03b4bf985a31b3aa7f4bba430d5dad3d9e1c94b83f56adeb4d2151b4fb7`.
- The exact two-root native build pair matched all five outputs byte-for-byte. CPU ABI positive and wrong-digest negative controls passed.
- Installer assignment `sidecar-r3g2-installer-run-20261204T082700Z` ran for 798.469 seconds. The bounded unit’s install payload exited 0 with CPU quota 120%, 14 GiB memory maximum and zero swap; peak memory was 4,328,062,976 bytes. The disabled wizard passed without pool contact, and the ordinary public installer refused the internal artifact before writes.
- The enclosing install runner ended with status 2 because its final comparison expected a missing empty GPU-owner prestart file. This is recorded as an incomplete wrapper result, not an overall clean lifecycle pass. No physical GPU arithmetic or proof generation ran.
- A separate bounded uninstall assignment passed: the wrapper, managed installation, source and build were removed; configuration and device binding were preserved byte-identically. The unit ended cleanly with an empty cgroup.
- Evidence summary: `b9fb71aceb85d48457c5157705f92385dc7d77516ec3f801341d22931f91d9e2`. Full private evidence manifest: `65d6b54136fb524e0bb3599fd517224e0be27e5fb2d08b7fe38d5e6c6781cd4b`.

Physical RTX 3080 arithmetic/proof qualification, redistribution clearance, public signing/release review and owner publication approval remain separate open gates.

## FPGA results

- Pearl x⁷ four-context RTL regression passed 1,006 batches / 4,024 values for both arithmetic profiles. Backpressure, independent cancellation, stale-generation suppression, reset and tags passed. Its separate characterization measured 25–26 edge latency and 27–28 edge accepted-input initiation interval.
- The corrected width-12 Poseidon reference RTL run passed 29 comparisons: four official vectors, eight independent-reference cases and 17 proof-stage permutations.
- Standalone shift/add MDS RTL passed 3,288 row outputs, four stock vectors and 64 seeded permutations under two profiles, with seven-edge latency and initiation interval 1.
- The QNN operand-cache functional RTL regression passed. A separate cache-to-tile INT8/W4A8 integration smoke also passed; the full new BRAM mapping and candidate inference synthesis have not run. A fresh BRAM admission was refused before execution because the preserved Command Center collector is not qualified by the current Vivado scope guard. No historical bitstream was rebuilt or programmed.

## Independent accelerator checks

- Two independently admitted Octominer SM86 offline transfer studies completed on RTX 3070 and RTX 3060. Each matched 13 stock-check groups across 240 timed windows; the observed links were 5.0 GT/s x16 and 2.5 GT/s x1, respectively. Separate timed board-energy brackets were collected. These are bounded offline CUDA/transfer measurements, not mining qualification or a matched same-link comparison.
- AMD's bounded ASUS arithmetic campaign passed eight matched blocks and 5,632 reference-checked candidate values. Its later warm-response stage stopped at a scan-coverage assertion before any temperature/fan threshold was crossed; sustained warm-load qualification remains open.

## Next gates

The final R3g2 release candidate still needs a cleanly recorded installer lifecycle outcome, selected-device RTX 3080 physical correctness and independent proof verification, redistribution evidence, signing review and explicit publication authorization. FPGA BRAM and INT8/W4A8 work are new synthesis campaigns and require their own fresh guarded allocations. No public release is authorized.
