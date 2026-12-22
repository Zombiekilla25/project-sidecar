# Project Sidecar roadmap

[Home](README.md) · [Release verification](docs/release-verification.md) · [Benchmark results](docs/benchmarks.md)

Updated December 19, 2026. This page tracks seven ongoing projects. Each milestone describes the evidence we need before we can claim support.

## Linux and Pearl

| Project | What works today | Next milestone |
| --- | --- | --- |
| Linux source beta | We published an Ubuntu 24.04 source prerelease on December 6. Its signed verification index expired December 13. | Renew and verify the signed index for the unchanged source package. Wait for that update before installing. |
| Pearl mainnet | A separate development adapter ran SRBMiner-MULTI on an RTX 3080. The native backend has passed offline proof checks. | Match a native submission to a real operator receipt, then measure sustained work on one GPU before testing two. |
| FP8 throughput | We have measured search, CPU proving and verified work on private Testnet2. | Compare identical jobs from receipt through verification. Include rejected work, elapsed time and energy measurements where available. |
| Public FP8 pools | Private Testnet2 runs have produced accepted shares. | Verify compatibility with an eligible public pool, including job changes, reconnects and independently confirmed receipts. |

## Hardware and platforms

| Project | What works today | Next milestone |
| --- | --- | --- |
| FPGA acceleration | One FK33 processed a live Pearl job without a qualifying winner. Pearl FP8 [diagnostic synthesis](docs/benchmarks.md#december-22-utc--fk33-pearl-fp8-diagnostic-synthesis) completed; pre-route timing margins are negative. A separate ZMR digest component met its 5 ns routing constraint. | Review Pearl implementation inputs, route and verify a bitstream before a matched one-GPU/one-FK33 trial. Separately verify a complete ZMR hash against the reference, whole-design fit and timing before a one-card trial. |
| Windows | Preparatory checks cover the native toolchain and worker setup. | Test installation, proof correctness, temperature monitoring and recovery on each supported GPU model. |
| Distributed proving | Offline tests exercise worker queues, stale results and cancellation. | Test authenticated workers on separate hosts, including recovery and a matched single-host comparison. |

## Follow the work

The [engineering plan](docs/roadmap.md) explains the longer-term design. [Run reports](docs/run-logs/) and the [benchmark ledger](docs/benchmarks.md) document measured results and limitations. Performance targets are provisional until tests cover the complete workload.

Use [Issues](https://github.com/Zombiekilla25/project-sidecar/issues/new/choose) for bugs and feature requests. The team tracks day-to-day engineering work separately. See the [security policy](SECURITY.md) for private reporting.
