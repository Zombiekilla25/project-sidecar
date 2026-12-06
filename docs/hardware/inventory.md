# Hardware coverage, December 6, 2026

The Linux, Windows and FPGA inventories below count physical devices separately from benchmark results. Results with different algorithms or memory sizes have separate entries in the [measurement ledger](README.md). The owner confirmed that the newer Windows computer has an **RTX 5060**. The previously mentioned RTX 5080 is **not owned** and has been removed from the test queue.

| Platform | Observed devices | Measurement or remaining condition |
|---|---|---|
| Ubuntu 24.04, Core i9-9900K | Two RTX 3080 10 GiB | The compute card has scored 30-minute intervals for private Testnet2 FP8 and for current-mainnet PearlHash at 220 W. The other card drives the desktop. |
| Ubuntu 22.04, Pentium G4400 | Two RTX 3070 8 GiB | One card completed the 72-block arithmetic fixture. Its result applies to that card. |
| Same seven-card rig | One RTX 3060 12 GiB and one RTX 3060 8 GiB | The 12 GiB card completed all 72 blocks. The 8 GiB card requires a separate device-bound run. |
| Same seven-card rig | Two RTX 3060 Ti 8 GiB | One card has an outstanding historical PCIe/Xid fault. The other has a reviewed fixture and a verified exclusive lock; its 200 W electrical and loaded-cooling envelope remains open. |
| Same seven-card rig | One RTX 3080 10 GiB | The Ubuntu 24.04 desktop result does not qualify this Jammy board. |
| Ubuntu 26.04.1, Pentium G4400T | Eight AMD Navi 23 devices, including the selected ASUS RX 6600 XT | Two current samples found no miner or device-file owners. The selected board passed the installed OpenCL loader and cold admission checks. A CPU-only addressing differential matched 66,205/66,205 cases (7,688 new-branch cases); no GPU device calls. Target compilation and loaded electrical envelope remain open. Other boards retain their individual subsystem identities in the private inventory. |
| Native Windows, Core i5-14400F | One RTX 5060 8 GiB | CUDA 13.5 and MSVC tools identified. PowerShell parsed five staged scripts. [Compile-only launcher](https://github.com/Zombiekilla25/project-sidecar/issues/11#issuecomment-7460915809) passed 25/25 portable tests; native compile and GPU execution remain untested, pending live CPU-package feed and accessible pinned interpreter. |
| Native Windows, 20 logical CPUs | One RTX 3060 12 GiB | The native CUDA/MSVC/Rust/Python development environment was unavailable in the enrolled session. |
| Ubuntu 26.04, Core i7-7700K | CPU proof worker | A real off-host proof stopped at the 75 °C guard. See the measured peak and incomplete proof in the ledger. |
| Ubuntu 22.04, Intel N100 | CPU verifier | The user manager delegates memory and task controls. A one-logical-CPU verifier with affinity changes denied reached the host swap-out stop. |
| Commissioned FK33 hosts | Six cards on one host, two on the other | One active vendor worker owned all six card descriptors. On the other host both cards were present and no matching vendor worker was visible. No per-card rate, shares, watts or temperatures could be verified from the available output. |

The matched FK33 accelerator route passed at a 6.667 ns clock constraint. It is a tool result; it supplies no physical throughput measurement. A separate [current-mainnet V3 host/RTL canary](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7461059000) matched 66 digest/target comparisons and replayed 20 transcripts offline; native ES1 image, restore and mailbox remain open. Details are in [issue #4](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7459466034).
