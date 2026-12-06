# Product and engineering roadmap

See [the founding vision](vision.md) for the long-term product direction and product principles. This roadmap separates the Linux beta from post-beta platform work.

## P0 — First Linux Pearl beta

Status: ACTIVE — clean-user testing exposed Cargo-directory-dependent Rust build outputs. The targeted correction and corrected-package qualification remain open; no public miner download is available. See the [December 5 diagnostic summary](run-logs/2026-12-05-linux-beta-reproducibility.md).

- Ubuntu 24.04 x86-64, with installation, configuration, monitoring, start/stop, recovery, and clean removal documented and qualified.
- Qualify GPU mining and CPU-assisted proving on the exact release artifact. List only individually qualified NVIDIA RTX 30-series models.
- Keep standalone CPU-only mining as separate post-beta work; CPU-assisted proving does not establish CPU-only mining support.
- Use private Testnet2 for bounded qualification; the beta is intended to be free with no developer fee.
- Complete exact-source and generated-executable integrity, build reproducibility, ABI, device, independent verification, customer install, benchmark, mining, removal, source-distribution, license-notice, and owner-approval gates.

Public-pool acceptance is tracked separately and is not a substitute for private Testnet2 qualification. Windows, HiveOS, RabidOS, AMD, distributed acceleration, and FPGA support do not block this first beta.

The corrected release candidate remains unavailable until its package-specific qualification and applicable release requirements are satisfied. Earlier artifact-specific evidence retains its original scope. See [beta qualification issue #15](https://github.com/Zombiekilla25/project-sidecar/issues/15).

## Post-beta sequence

### 1. Improve qualified workloads

Improve verified work rate, latency, energy efficiency, and memory utilization on already supported hardware. Use matched, reproducible measurements and retain independent verification.

### 2. Expand hardware and operating modes

Qualify additional NVIDIA and AMD GPUs and CPU configurations. Revalidate each operating mode on exact artifacts. Develop Windows, HiveOS, and RabidOS support as separate platform efforts.

### 3. Build reusable heterogeneous-compute foundations

Develop algorithm-independent workload-provider interfaces, device capability descriptors, benchmark contracts, explicit resource assignment, leases, and authenticated worker interfaces. Keep algorithm-specific adapters outside these foundations.

### 4. Security architecture and threat-model gate

Status: REQUIRED BEFORE ENABLING NETWORKED OR REMOTELY MANAGED FEATURES; not a blocker for the local first beta.

Define trust boundaries, assets, adversaries, protocol requirements, workload isolation, update security, privacy, and recovery. Review mutual authentication, enrollment, leases, result verification, dependencies, and updates as an integrated system. Require controlled adversarial testing and independent security review before enabling distributed execution or dashboard management. See [the security architecture and threat model](security-architecture.md) and [the vulnerability reporting policy](../SECURITY.md).

### 5. Coordinate authorized devices

Develop opt-in local-network discovery, explicit secure enrollment, capability inventory, cooperative scheduling, bounded queues, stale-work rejection, fallback, and recovery. Discovery alone grants no permission. Cross-machine execution is enabled only for authenticated enrolled workers and independently verified results.

- Authenticated distributed proving: [issue #13](https://github.com/Zombiekilla25/project-sidecar/issues/13).
- Historical cluster discovery/scheduling proposal: [issue #14](https://github.com/Zombiekilla25/project-sidecar/issues/14), currently closed with unchecked acceptance items. Treat it as a prior requirements record; reconcile its tracking status before scheduling implementation.

### 6. Add monitoring and controlled management

Build browser-based cluster monitoring for enrolled devices, capabilities, health, active jobs, telemetry, verified work, errors, and recovery. Introduce remote controls only after worker authentication, role boundaries, local safety limits, audit history, recovery, and the security gate have been qualified.

- Historical dashboard proposal: [issue #19](https://github.com/Zombiekilla25/project-sidecar/issues/19), currently closed with unchecked acceptance items. Its issue state does not mean the dashboard is implemented or available.

### 7. Advance FPGA and specialized compute

Continue reusable FPGA infrastructure, mining acceleration, AI inference feasibility, and PCIe/HBM integration separately from the Linux beta. Qualify software-reference parity, resource use, routed timing, recovery, and end-to-end verified benefit before making performance claims. The detailed accelerator milestone is [issue #4](https://github.com/Zombiekilla25/project-sidecar/issues/4).

## Historical FK33 implementation phases

The following phase list preserves earlier accelerator milestone records. Its PASS and READY labels describe the listed work at that time, not current physical deployment readiness or engineering-sample entitlement. In particular, Phase 2 readiness covers offline implementation; its one-card hardware canary remains a separate qualification step. Consult [FPGA issue #4](https://github.com/Zombiekilla25/project-sidecar/issues/4) for current blockers. These phases do not change the Linux beta release gate.

### Phase 1 — Stable FK33 runtime

Status: PASS

- V5.3 PearlHash compute qualification
- resident fast reload
- authenticated rollback
- coordinated multi-card pod
- V7 same-generation job renewal
- controlled coordinator-loss recovery
- L02 S05 authenticated persistent-quarantine recovery qualified offline (1,253/1,253 retained tests)
- S05 target userspace compatibility qualified (1,253/1,253 locally and on target; exact descriptor inventory retained)

### Phase 2 — PCIe hardware bring-up

Status: READY

- Gen3 x4 XDMA design implemented offline
- routing/timing/DRC complete
- release bitstream packaged
- host tools prepared

Next:

- guarded one-card hardware canary
- enumerate endpoint
- verify build identity
- validate DMA reads/writes
- preserve JTAG/BSCAN recovery path

### Phase 3 — Transport benchmark

Status: NOT STARTED

Measure round-trip latency, bulk bandwidth, transfer-size crossover points, CPU overhead, and pipeline overlap.

### Phase 4 — First GPU→FPGA work item

Status: NOT STARTED

Send a real GPU-produced PearlHash intermediate through the FPGA and verify the returned result against the GPU reference. The initial goal is correctness and measured transport cost, not a speedup claim.

### Phase 5 — Useful offload

Status: EXPERIMENTAL

Evaluate larger work units that can remove dependency-heavy GPU work, including transcript/fold work, compact partial reductions, hash-side work, and shared invariant/noise setup.

### Phase 6 — Eight-card Sidecar pod

Status: EXPERIMENTAL

Scale the winning offload across all eight FK33s with coordinated dispatch and work partitioning.

### Phase 7 — Integrated miner

Status: FUTURE

Integrate the sidecar path into a production miner only after deterministic correctness, positive end-to-end speedup, recovery testing, long-duration soak, and pool validation.
