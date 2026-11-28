<p align="center">
  <img src="assets/project-sidecar-logo.png" alt="Project Sidecar" width="512">
</p>

# Project Sidecar

**Giving older graphics cards a new lease on life.**

Project Sidecar is building an open-source cryptocurrency miner designed to keep NVIDIA RTX 30-series graphics cards useful for mining Pearl (PRL) after its upcoming FP8 mining update.

## What are we trying to do?

Many miners are concerned that their older graphics cards will no longer be able to mine Pearl after the update. We're working on software that allows those cards to perform the required calculations, even though they lack native FP8 hardware.

Our first goal is simple: **get a working miner into people's hands.** We can improve its speed later.

## Where are we now?

**In development — not yet available for download.**

- We've successfully tested the required calculations and verified mining proofs on RTX 3080 cards in our local test environment.
- We're working toward accepted mining shares using real test-network jobs.
- We plan to test RTX 3060, 3060 Ti, 3070 and 3080 cards on our own hardware.
- Windows support and cooperation between multiple computers are in development.

Public pool acceptance and real-world mining performance are not yet confirmed. There is no public miner release at this time.

## Planned support

| Hardware and software | Goal |
| --- | --- |
| NVIDIA RTX 30-series | First priority |
| NVIDIA RTX 50-series | Additional support |
| Linux, HiveOS and RabidOS | Simple mining setup |
| Windows | Native command-line miner |

The miner is intended to be free to download, with open-source code and a clearly disclosed developer fee. Release and redistribution requirements still need to be completed.

We plan to leave overclocking and power tuning to existing tools such as HiveOS, RabidOS and MSI Afterburner.

## What's next?

1. Get Pearl mining working on RTX 30-series cards.
2. Test more graphics cards and improve performance.
3. Make the miner easy to install and use.
4. Allow multiple computers to work together.
5. Explore FPGA acceleration, additional mining algorithms and a browser-based monitoring dashboard.

## Follow our progress

- [Development roadmap and issues](https://github.com/Zombiekilla25/project-sidecar/issues)
- [Releases](https://github.com/Zombiekilla25/project-sidecar/releases)
- [Detailed engineering history](docs/milestones/2026-11-28-readme-history.md)
- [Technical reports](docs/milestones/)

**Our goal is to make the hardware you already own useful for longer.**
