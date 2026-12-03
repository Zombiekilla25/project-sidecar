# Project Sidecar — founding vision

## Purpose

Pearl FP8 is Project Sidecar's first market-entry opportunity. It gives miners a way to keep compatible, older GPU hardware useful through Pearl's algorithm transition. Pearl is chapter one of Sidecar, not the product's final scope.

Project Sidecar is intended to become a secure, user-controlled platform for combining heterogeneous compute resources across a user's authorized devices. It may serve mining, AI inference, paid compute, specialized compute, or mixed workloads when those workloads are supported and measured.

This document describes product direction. It does not claim that future platform capabilities are implemented or available.

## Long-term product

The platform is intended to help a user:

1. Discover compatible devices on an authorized local network.
2. Explicitly enroll and authenticate each participating device.
3. Inventory CPU, GPU, FPGA, memory, supported software backends, and relevant operating limits.
4. Benchmark supported workload contracts and compare verified performance, energy use, and operating cost.
5. Select workload classes, allocate individual devices, and set resource and safety limits.
6. Coordinate work across devices when measured end-to-end results justify it.
7. Monitor enrolled systems centrally through a browser interface, with authenticated management added only after its worker and recovery contracts are qualified.

Potential workload choices include cryptocurrency mining, AI inference, paid compute, specialized computation, and user-selected combinations. A workload becomes selectable only after its provider, correctness, isolation, resource ownership, and recovery behavior are qualified.

## Product principles

- **User control:** Discovery is opt-in. A device must be explicitly enrolled before it receives work. Users can select and remove devices and workloads.
- **Secure execution:** Authenticate peers, bind work and results to leases and device identities, reject stale or duplicate results, and independently verify correctness before acceptance.
- **Isolation and ownership:** Keep workloads inside bounded, attributable processes. Enforce exclusive device leases, resource limits, and explicit permissions.
- **Safe recovery:** Define stop, cancellation, expiry, restart, and idle-restoration behavior before enabling remote management or unattended execution.
- **Measured decisions:** Benchmark representative end-to-end work. Report verified output, latency, resource use, and energy with coverage and limitations. Do not infer profitability from raw attempts or incomparable workloads.
- **Reusable interfaces:** Prefer workload-provider interfaces, device capability descriptors, benchmark contracts, resource leases, and authenticated worker APIs that do not encode Pearl-specific assumptions into foundational platform services.
- **Honest availability:** Separate implemented features from planned work and distinguish proving from search, candidate attempts from accepted work, and local verification from external acceptance.

## Release boundary

The immediate goal is the first Linux Pearl beta on Ubuntu 24.04. The beta's P0 work is exact-package build and integrity, installation and removal, separately qualified operating modes, supported NVIDIA RTX 30-series hardware, CPU-assisted proving where supported, private Testnet2 operation, and clear user instructions. The beta is intended to be free to use with no developer fee.

Standalone CPU-only mining must be qualified as a complete mining path if a supported reference/runtime provides it. CPU proving or CPU-assisted GPU mining does not establish CPU-only mining support. The current R3g package refuses standalone CPU-only mining dispatch, so it must not claim that mode.

The current R3g candidate remains internal-only and is not available for download while its exact build and release gates are pending. This vision does not alter those gates. Public-pool acceptance, Windows, HiveOS, RabidOS, AMD, multi-host acceleration, and FPGA support are outside the first beta's critical path.

## Future platform areas

These areas are planned directions, not present product capabilities:

- **Device and workload foundation:** Versioned capability descriptors, provider interfaces, benchmark contracts, leases, resource assignment, and authenticated worker interfaces.
- **Local cluster coordination:** Opt-in discovery and explicit enrollment, capability inventory, cooperative scheduling, bounded work queues, local fallback, reconnect handling, and verified result return.
- **Distributed proving and compute:** Authenticated multi-host proving and other partitionable work, with matched single-host comparisons and independent verification. See [issue #13](https://github.com/Zombiekilla25/project-sidecar/issues/13).
- **Monitoring and management:** A browser-based view of enrolled hosts, devices, jobs, telemetry, verified work, errors, and recovery state. Add control actions only after authenticated worker APIs and recovery behavior are qualified. The historical [cluster discovery issue #14](https://github.com/Zombiekilla25/project-sidecar/issues/14) and [dashboard issue #19](https://github.com/Zombiekilla25/project-sidecar/issues/19) are closed records whose acceptance checklists remain incomplete; their status does not mean these features are shipped.
- **Additional providers and platforms:** Further NVIDIA and AMD devices, Windows, HiveOS, and RabidOS, each with independent compatibility and qualification.
- **FPGA and specialized compute:** Reusable accelerator infrastructure, mining engines, AI inference feasibility, and PCIe/HBM integration. The active qualification plan is tracked in [issue #4](https://github.com/Zombiekilla25/project-sidecar/issues/4). FPGA research is algorithm-independent where practical and proceeds separately from the Linux beta.

## Security and roadmap governance

Security is a foundational requirement for networked Sidecar services. The [security architecture and threat model](security-architecture.md) defines the future distributed-management gate, and the root [security policy](../SECURITY.md) gives a private vulnerability-reporting route. These requirements do not expand the immediate local Linux beta.

The [engineering roadmap](roadmap.md) sequences these workstreams and preserves the existing FK33 implementation phases. GitHub issues remain the detailed acceptance records. Closing an issue or completing an offline prototype does not establish that a feature is available to customers. Reconcile status and acceptance criteria before scheduling or making a public capability claim.
