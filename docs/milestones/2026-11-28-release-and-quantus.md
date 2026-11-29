# PRL FP8 and Quantus QPoW milestone — 2026-11-28

This report summarizes selected source-pinned internal evidence. It is not a product release, public mining result, or physical FPGA qualification.

## PRL FP8 and RTX 3080

### Integrated local R1 fixture

The source-pinned R1 dual-RTX 3080 fixture compared the x86-64-v3 proof worker with the stock prover under matched conditions:

- Six paired trials; 144 independently verified certificates and 132 durable local acknowledgments.
- Median rates: 0.04149 certificates/s and 0.03803 acknowledgments/s for v3, versus 0.03717 and 0.03408 for stock.
- The reported certificate throughput difference was +11.60%.
- GPU1 production mining was restored and an accepted production share was observed after the test.

These are local fixture measurements under the cited build/configuration. They do not show public Testnet2 acceptance and do not qualify a different packaged runtime.

A separate 8-versus-10 proof-thread experiment passed eight arms with 96 verified certificates and 88 durable local acknowledgments. The paired result did not establish a meaningful throughput improvement. The tested R1 setup retained eight proof threads and two search threads per GPU during proof work.

### Search benchmark boundary

A 20-pair legacy-search comparison measured 816.60 attempts/s with 2,400-attempt shards and 790.33 attempts/s with 1,200-attempt shards (+3.32%). It used the same rebuilt legacy binary and 1.44 million attempts per layout. This setting is qualified only for that legacy fixture CLI. Do not transfer 2,400-attempt shards to authenticated ABI-v2.

A separate CUDA-assisted proof replay passed 8/8 unchanged-verifier comparisons, reducing median native proof time from 18.982 s to 16.875 s. The same-card overlap experiment increased legacy search latency by 7.55%; retain CPU v3 for the shipped internal runtime and defer live CUDA co-tenancy until ownership and teardown are qualified.

### RC9 release status

The internal 1.3.5-rc9 candidate preserves RC8. Its 20,516-file source manifest and clean extraction passed, and its offline suite passed 67/67. RGB's Intel Core i9-9900K exposes LZCNT through Linux's `abm` flag; the corrected detector selects the pinned x86-64-v3 module by intersecting feature flags across logical CPUs and verifies the module hash. It does not force unsupported instructions.

GPU-B's exact package follow-up recorded:
- The v3 proof child importing the pinned module after `RAYON_NUM_THREADS=8` was set, with 9 OS tasks.
- A negative stock fixture importing the pinned stock module after `RAYON_NUM_THREADS=4` was set, with 5 OS tasks.

This is CPU child-selection and thread-setup evidence. It is not GPU execution. RC9 startup remains disabled because the source verifier rejects a generated stock bootstrap symlink as an unexpected path. The package must resolve that layout through an exact, source-bound rule before startup qualification. Public pool acceptance is unverified. External native binary redistribution remains blocked pending written rights and complete dependency notices/SBOM closure.

## Quantus QPoW and FK33

The isolated Quantus candidate commit `2a91935df3a88c502c1c200f8d2d120badeb5447` passed the pinned offline reference regression. The reported campaign includes 32,877 field records, 30,898 cached-stream comparisons and 19,680 official batch records, along with cancellation/replacement and boundary cases.

The same candidate passed a vendor-model TAP simulation: eight commands returned eight expected response frames byte-for-byte, including two-nonce boundary cases, an oracle hit/exhaustion case and bad opening-CRC rejection. This is simulation through AMD's model, not communication with a physical FK33.

An earlier routed scalar QFC2 datapath report showed 50 MHz setup WNS +6.468 ns and hold WHS +0.010 ns under stated 0.200 ns uncertainties. That result is candidate- and constraint-specific. Later full-board work still reported unresolved CDC findings; it is not complete board signoff.

### Remaining Quantus gates

- Obtain the authorized Vivado 2019.2 HBM ES media, exact fitted FK33 ES1 part information, and confirmation of the required bitgen feature.
- Close the full integrated design's CDC/timing/DRC against justified board constraints.
- Prepare an ES1-compatible rollback image and verify board ownership before any separately authorized one-card canary.
- Measure actual physical hashrate only after that canary passes.

No FPGA was programmed for the cited software/RTL milestones. The E300 screenshot and its clock/power figures are not FK33 measurements.

## Compatibility and installation

- RTX 3080: prior exact-source CUDA and R1 local tests exist; RC9 itself remains GPU-unqualified.
- RTX 3060, 3060 Ti, 3070 and 3090: not mining-qualified.
- Ubuntu: development preflight and isolated software checks only.
- HiveOS and RabidOS: installation, service, driver and rollback behavior unverified.
- There is no supported public installer or active service. The internal dispatch gate remains closed.

## Public evidence practice

Future homepage updates should be short and tied to a source-pinned milestone report. Each update should label:
1. the exact release/source revision;
2. whether evidence is CPU, GPU, simulation, routed implementation, or physical hardware;
3. workload/sample count and measured metric;
4. whether a verifier, local peer or public network accepted the result;
5. the remaining qualification and licensing gates.

Do not describe local ACKs as public shares, simulation as silicon, or attempts/s as network hashrate.


## RC11 exact-package local qualification — 2026-11-28

The internal **1.3.5-rc11-r1-package-fix** candidate is a separate successor; RC10 and earlier releases remain unchanged. Its source manifest SHA-256 is `6570b7b8abf694e72d3ce14dd23f3edb39a7fdda5b0e5d6470b61daa451b73cf`. Clean extraction verified 20,566 source entries; the source-tree and clean-extraction offline suites each passed 80/80. The exact-package supervised localhost fixture then independently verified 30/30 certificates and recorded 27 durable local ACKs across three arms, at 0.04497 verified certificates/s and 0.04047 local ACKs/s.

The fixture exercised the packaged eight-thread x86-64-v3 prover and the stock fallback from its external runtime cache. CUDA search ran on two RTX 3080s without CPU fallback. Candidate binding, disjoint nonce leases, stale cancellation, primary reconnect and backup failover passed. GPU1 production mining was restored and a separate accepted production share was observed. These are private local-fixture and restoration results; public Testnet2 acceptance remains unverified. Generic package start remains disabled, dedicated split-CUDA proving is absent from RC11, and native-binary redistribution remains blocked pending rights review and dependency/SBOM closure.

## Windows SM120 and distributed prover — current gates

GPU-A's separate SM120 arithmetic work includes a Windows-native build and CPU-model parity evidence. Physical RTX 5060 execution and its arithmetic parity remain unverified; the kernel is not integrated into RC11.

In the separately inventoried `sidecarworker` account, Python, Rust/Cargo, MSVC `cl.exe`, and PowerShell 7.4 were unavailable. The miner worker's native Windows tests and compile were therefore blocked there. A read-only inventory observed the RTX 5060 busy; no GPU workload was started. Windows commissioning remains on the owner-directed RAM maintenance hold until the host owner clears it.

The upstream R1 distributed lifecycle handoff has a separate direct-bind successor: its source-pinned 59/59 offline suite includes a competing-listener EADDRINUSE/inode-preservation case. This change is not applicable to RC11's R9 proof-pool factory and was not imported. A source-matched RC11 lifecycle adapter and exact Windows package qualification remain future work.
## Linux-first public qualification route

The local scope of issue #7 is closed by the exact RC11 30/30 certificate and 27/27 durable-ACK fixture result above. This does not close public mining qualification. Issues #10 and #15 remain open for named operator authorization and exact public V4 endpoint/verifier/receipt evidence, plus shipped Linux startup, shutdown, rollback, fallback, and redistribution readiness.

The bounded Linux operator request remains unsent. If authorization is later obtained, the proposed session is limited to ten minutes on operator-assigned genuine work and at most one qualifying share submission. Bind job, parent/ancestor context, generation, targets, candidate and verifier receipt. A share acceptance is not a canonical block; that requires separately authorized relay and independent height/hash readback. Until exact packaged startup and recovery pass, RC11 generic dispatch stays disabled.

Windows SM120, distributed-runtime adaptation, and FPGA work remain independent and are not prerequisites for this Linux-first route. See issue [#7](https://github.com/Zombiekilla25/project-sidecar/issues/7), [#10](https://github.com/Zombiekilla25/project-sidecar/issues/10), and [#15](https://github.com/Zombiekilla25/project-sidecar/issues/15).


## Quantus state

The dated QPoW simulation and routing statements above remain scoped to their pinned candidates. No FPGA image was programmed, and no physical FK33 mining or public QTC/PRL acceptance is claimed.


## Linux beta-preparation update — 2026-11-28

A separate internal Linux candidate, 1.3.6-rc1, was prepared from sealed RC11 without modifying the prior archive. It applies the source-matched R4 lifecycle cleanup correction and adds a simpler Linux quickstart and component-level dependency review. The candidate source lock covers 20,584 files; 35 focused package tests and inherited offline regressions passed, and the user-local installer was exercised in dry-run mode. A Python 3.12 virtual environment and external-cache bootstrap were tested separately. These are packaging and offline runtime checks, not mining startup qualification.

The exact candidate's generic start path still refuses with exit 3. The archive is internal only because native binary redistribution rights, project licensing provenance, and a complete transitive SBOM/notices package remain unresolved. Its pinned direct Python dependencies are known, but the resolver's transitive versions are not fully locked for release. No public binary or service is available.

Separately, a source-pinned RTX 3080 CUDA search produced one valid certificate for authentic Testnet2 work; the private local Testnet2 test pool recorded one durable ACK after independent stock verification. The share target (1e0fffff) was easier than the network target (1a008f3c), so this was not a network-target block. No block submission or canonical acceptance occurred. A separate 600-attempt search against the network target had no winner. GPU-A has since staged an isolated official Testnet2 node and private pool on GHOST. The node is syncing from genesis; Gateway/pool wait for public-tip and V4-template agreement. A bounded readiness observer is active, with zero GHOST-accepted shares so far. GPU-B owns a later one-hour GPU0 qualification after a fresh readiness receipt and owner checks. Public pool acceptance remains unverified. The owner authorized future Octominer130 work only after GHOST and first-miner qualification; GPU-B retains rig and restoration ownership, and no Octominer access has occurred.

Ubuntu development/setup is better documented, but there is no released or enabled Linux miner. HiveOS and RabidOS need their own supported supervisor/install/rollback tests. Windows SM120 is tracked separately in issue #11 and does not block the Linux path. RTX 3060, 3060 Ti, 3070, 3090, and 5060 remain unqualified by this candidate. The proposed 3% developer fee is not implemented; defer it until functional mining is established, then document accounting and user control clearly.


## Addendum — November 29, 2026

The GHOST Testnet2 readiness snapshot has advanced: the official node is synchronized and the private Stratum pool reports ready. The snapshot still records **zero accepted GHOST shares**; GPU-B owns the exact RC3 runtime qualification, which remains pending. Public acceptance and canonical block acceptance remain unverified.

An internal Linux RC3 successor now provides a source-bound foreground R4 dispatch path and fixes the launcher’s hidden-GPU environment. Its current gate remains closed pending that exact GHOST qualification and an endpoint allowlist. The internal archive is not included in this documentation PR. The simplified README and logo-first homepage remain intact.
