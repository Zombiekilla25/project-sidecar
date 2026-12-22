<p align="center">
  <img src="assets/project-sidecar-banner.jpg" alt="Project Sidecar — CPU, GPU and FPGA concept artwork" width="1000">
</p>

# Project Sidecar

**Giving your hardware a new lease on life.**

Project Sidecar pairs NVIDIA GPUs with CPU proof generation for Pearl (PRL) FP8 Testnet2. We’re also testing how existing GPUs and FPGA cards can share work. The Linux beta is free and has no Sidecar developer fee. Testnet2 work earns no mainnet rewards.

[Roadmap](ROADMAP.md) · [Benchmarks](docs/benchmarks.md) · [Research dashboard](https://sidecar-research.cherry-crumb-9011.chatgpt.site) · [Release status](RELEASE_NOTES.md) · [Report a bug or request a feature](https://github.com/Zombiekilla25/project-sidecar/issues/new/choose)

## Linux source beta

> [!WARNING]
> **Wait for renewed verification before installing.** The signed release index expired on December 13, 2026. A matching checksum alone does not establish that a release is current. Keep the installer’s verification checks enabled.

The [December 6 prerelease](https://github.com/Zombiekilla25/project-sidecar/releases/tag/1.3.6-rc6i-r3g2-linux-alpha-source-candidate) contains source for Ubuntu 24.04 x86-64. The [verification notice](docs/release-verification.md) lists the exact archive, signing identity and checksums. The [qualification record](docs/run-logs/2026-12-06-linux-source-beta-release.md) explains which installation and proof tests ran on an RTX 3080.

| If you want to… | Current status |
| --- | --- |
| Try Pearl FP8 on Linux | The beta targets Testnet2. Fresh installation awaits a renewed signed index. |
| Mine Pearl mainnet | A [separate development adapter](docs/prl-mainnet-srbminer.md) uses SRBMiner-MULTI with its own 2% fee. The December 6 beta does not include this adapter. |
| Use Windows, multiple proving hosts or FPGA acceleration | These are [development projects](ROADMAP.md). We have not qualified them for the Linux beta. |

## What we’ve measured

On one RTX 3080, a private Testnet2 run recorded 37 independently matched accepts and two rejected submissions over about 30 minutes. Results include CPU proving time. A separate mainnet test used an external miner and a different unit of work. See the [measurement conditions and results](docs/benchmarks.md) before comparing rates.

[![Native FP8 private Testnet2 serial proof-thread comparison: +105.07% independently credited expected work per second versus four threads](assets/sidecar-fp8-live-thread-scaling.svg)](docs/benchmarks.md#december-67-utc--native-fp8-serial-live-proof-thread-scaling)

See the [hardware inventory](docs/hardware/inventory.md), [technical reports](docs/milestones/), [earlier development notes](https://github.com/Zombiekilla25/project-sidecar/blob/704bec339ee2adff220a96ae2de51aebdbc1daa8/README.md) and [changelog](CHANGELOG.md) for the evidence behind these results.

The FK33 development track completed an [offline XDMA output-product diagnostic](docs/benchmarks.md#december-21-utc--fk33-xdma-output-product-diagnostic) and a [reviewed diagnostic synthesis](docs/benchmarks.md#december-22-utc--fk33-pearl-fp8-diagnostic-synthesis). Pre-route timing margins remain negative; implementation, bitstream and physical accelerator qualification remain open. This is not a mining speedup.

## Get involved

- [Report a reproducible bug or suggest a feature](https://github.com/Zombiekilla25/project-sidecar/issues/new/choose). Include the version, operating system and hardware model. Remove wallet addresses, credentials and device identifiers.
- [Report security concerns privately](SECURITY.md).
- Follow the [public roadmap](ROADMAP.md) for planned capabilities and the [release page](https://github.com/Zombiekilla25/project-sidecar/releases) for published artifacts.

## Support Project Sidecar

[![Support Project Sidecar on GoFundMe](https://img.shields.io/badge/GoFundMe-Support%20Project%20Sidecar-02a95c?style=for-the-badge&logo=gofundme&logoColor=white)](https://gofund.me/4b57b60df)

Contributions help pay for FPGA development tools, hardware testing and additional platforms. Sharing the project or reporting a reproducible problem helps too.
