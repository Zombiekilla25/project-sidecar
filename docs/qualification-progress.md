# Qualification Progress

_Last updated: 2026-11-01_

## Current milestone

The FK33 PRL safety/qualification stack has reached a major checkpoint:

- Immutable V7 soak: **109/109 PASS**
- H0 regression: **67/67 PASS**
- Single-owner security regression: **51/51 PASS**
- Repeated H0 stress: **50/50 PASS**
- Read-only physical USB stability soak: **360/360 PASS**
- USB disappearances: **0**
- USB state changes: **0**
- Serious kernel USB errors during soak: **0**
- Programmer/tool provenance checks: **PASS**
- Serial qualification: **12/12 selected runs satisfy their declared oracle**
- Deterministic repeat pairs in the serial qualification set: **6/6**
- Parallel qualification: **cleared the ordered gate**
- Full qualification campaign: **started successfully**
- Current full-campaign progress at the first stop: **68 qualified case-runs, 1 unqualified case-run**
- Full qualification catalog audit: **322/322 unique cases**
- Qualification families represented: **24**
- H0-site union represented by the full catalog: **114/114**
- Cases without detected oracle fields in the catalog audit: **0**
- Final read-only canary readiness: **PASS** for candidate authentication, rollback authentication, programmer authentication, USB identity, and submission-disabled latch state.
- V4.1 integrated host candidate: **fixture-qualified** with 5/5 known bypass paths closed in the fixture model and no placeholder success paths remaining.
- V4.1 integrated regression groups: **35/35, 16/16, 644/644, 37/37, and 44/44 PASS**, plus 105 D01 checks, 23 prestart checks, 17 refusal checks, and the new integrated failure-injection group passing.
- Protected host installation: **PASS** with **6,278 candidate files verified**, static native admission installed, and direct unprivileged candidate/native execution denied.
- L02 S05 authenticated persistent-quarantine recovery: **OFFLINE QUALIFIED** with **1,253/1,253 retained tests PASS**, **44/44 dedicated recovery tests PASS**, 0 failures, and 0 errors.
- S05 target userspace compatibility: **1,253/1,253 PASS** locally and on target.
- Initial Project Sidecar production deployment: **COMPLETE**.
- Guarded production transaction: **60/60 planned mutations**, **0 unexpected mutations**, transaction committed.
- Installed-file verification: **40/40 PASS** for hash, ownership/group, and mode checks.
- Supervisor/worker runtime handoff and privilege separation: **PASS**.
- Production rollback path: **qualified**; no rollback was required by the successful deployment.
- Post-install read-only production soak: **15 minutes PASS** with stable service health and unchanged restart counters.
- Shared-ancestor mutation count during the successful deployment/verification path: **0**.
- Protected workloads remained stable across deployment and soak.
- One-card FK0957 hardware canary: **not authorized and not executed**.

No FPGA programming, real JTAG transaction, USB reset, mining configuration change, or pool-submission change was performed by the production deployment qualification or the read-only production soak.

## Qualification semantics

The qualification harness distinguishes between:

1. **Raw harness result**
2. **Qualification/oracle satisfaction**

Some negative containment tests intentionally fail closed. A raw FAIL can therefore still represent a successfully qualified safety branch when the authenticated case oracle explicitly requires that behavior.

For the full qualification campaign, the target remains:

- **644/644 case-runs satisfy their authenticated oracle**
- **322/322 deterministic repeat pairs**
- **114/114 H0-site union coverage on repeat 1**
- **114/114 H0-site union coverage on repeat 2**

Raw PASS/FAIL counts are reported separately and are not substituted for oracle satisfaction.

## Current validation notes

The ordered validation pipeline has now progressed through:

1. authenticated input/immutability gates
2. H0 regression
3. single-owner security regression
4. fixture/aggregation/static gates
5. T01 rootns smoke
6. serial qualification
7. parallel qualification
8. entry into the full 322-case campaign
9. protected-host installation and boundary qualification
10. S05 authenticated recovery and target-userspace compatibility
11. guarded production transaction qualification
12. real production installation
13. post-install read-only production soak

The first full-campaign stop occurred after 68 qualified case-runs when one case-run failed qualification. Immutable inputs remained authenticated and unchanged. That campaign gap remains separate from the now-complete initial production deployment milestone.

A previous heavy parallel qualification farm also established:

- 322/322 unique cases in the catalog
- 24 qualification families
- 114/114 H0-site union in the catalog
- final read-only canary readiness PASS
- four-worker rootns stress at 47/48 under deliberately heavy simultaneous host load, with the single miss being a T01 timeout

## V4.1 protected-host checkpoint

The V4.1 host-authority work converged from separate forensic/design lanes into one integrated candidate. The qualified fixture path covers static native admission, clean environment enrollment, hash-bound candidate/interpreter identity, D01 target-policy enforcement, three-principal authority binding, two-inventory regeneration, publication ordering, rollback, simulated SIGKILL next-start recovery, and recovery idempotence.

A protected release was installed on the development host and independently carried forward into the production Sidecar qualification path. Public-safe verification established:

- 6,278 candidate files verified after protected-boundary installation
- static native admission present
- protected ownership/mode boundary present
- direct unprivileged candidate access denied
- direct unprivileged native execution denied
- live source unchanged
- rollback/recovery prerequisites retained

This checkpoint did **not** authorize the FK0957 one-card hardware canary.

See [V4.1 protected host boundary milestone](v41-protected-host-boundary.md) for the focused checkpoint.

## S05 authenticated-recovery checkpoint

The L02 S05 offline software gate is closed.

The running-loss blocker was resolved by implementing an explicit authenticated lifecycle recovery transition rather than weakening persistent quarantine. The final retained suite passed 1,253/1,253 tests with zero failures and zero errors. Forty-four dedicated authenticated-recovery tests were added and all passed.

The qualified contract preserves persistent quarantine across ordinary reconstruction. Registry/object recovery alone is insufficient to release lifecycle quarantine; an explicit authorized recovery transition is required before normal restart may resume.

See [S05 authenticated persistent-quarantine recovery](s05-authenticated-quarantine-recovery.md).

## Initial production deployment checkpoint

The initial Sidecar production installation is complete.

Public-safe results from the final production path:

- production transaction committed successfully;
- **60/60** planned mutations applied;
- **0** unexpected production mutations;
- **40/40** installed-file integrity/ownership/mode checks passed;
- supervisor/worker startup and privilege separation passed;
- the runtime handoff/READY path passed;
- the authenticated rollback path remained available;
- no shared-ancestor metadata mutation was observed;
- protected workloads remained unchanged;
- the post-install service state remained stable for a **15-minute read-only soak** with unchanged restart counters.

This closes the initial deployment phase. The installed production runtime is now the known-good baseline for subsequent observability and acceleration work.

See [initial production deployment milestone](production-deployment-milestone.md).

## Pearl W3 accelerator implementation

The integrated Goldilocks/Poseidon12 W3 state ring closed a 150 MHz out-of-context route on the production VU33P target. Its setup slack was +0.835 ns and hold slack was +0.011 ns. The fixture used 44,259 LUTs, 27,009 registers, 48 DSPs and zero BRAM. [Routed milestone](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7457660398)

The grant-split successor separates the two operand-select controls at the existing grant edge. The focused RTL replay matched 1,938 multiplier packets and four independently checked full states over 3,137 clock edges. In matched synthesis, the successor used 42,116 LUTs, 27,135 registers and 48 DSPs, saving 2,396 LUTs (5.38%) and adding 209 registers. Setup WNS was +3.428 ns with zero failing endpoints. Pre-route hold remained open at −0.160 ns. [Synthesis milestone](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7458162939)

The grant-split checkpoint also closed at 150 MHz. It used 41,914 LUTs, 27,204 registers, 48 DSPs and zero BRAM. This saves 2,345 LUTs (5.30%) and adds 195 registers against the matched route. Setup slack was +0.679 ns, hold slack was +0.010 ns, and all 62,782 nets routed without errors or blocking DRCs. The critical select net had 64 sinks compared with 131 on the original critical grant net. The original ring retains 0.156 ns more setup margin. [Matched route milestone](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7459466034)

Physical ES1 qualification requires supported tooling and entitlement, native image acceptance and verified restoration. FK33 contribution to end-to-end Sidecar proving and mining throughput remains unmeasured.

## Current-mainnet Pearl V3 FK33 host/RTL canary — December 6, 2026

The [offline canary](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7461059000) matched 66 exact RTL digest/target comparisons (43 hits, 23 misses), independently replayed 20 captured transcripts, passed six host tests and missing/corrupted vector, reset, cancellation, stale-result and backpressure controls. Simulation measured 16 clock edges to first response and 18 edges between unstalled input admissions; this is not a measured hardware clock or mining rate. The reproducible source/fixture archive SHA-256 is `9fc0567bca5726ea0dc48ba1c3cc276b6917001fbe12951535fe53a7854dcc97`; two archive builds matched and 24/24 extracted inputs verified. The historical V5.3 physical proof replayed successfully under an easy stock-verifier target but missed its actual adjusted pool bound. No share was submitted or accepted in this qualification. The 144-byte request was subsequently bound to a native mailbox in simulation; see the follow-up below. Physical testing still requires a revision-compatible ES1 image, workload-matched restore and verified card custody. No card was programmed or vendor fleet changed. The earlier 150 MHz proof-component route is separate.

### Native mailbox and fresh-checkout backend follow-up

The [merged experimental patch PR #66](https://github.com/Zombiekilla25/project-sidecar/pull/66) records 60 exact simulated USER replies and two open-producer replies. The archive verified 46 entries including 13 ES1 inputs; stale/duplicate, cancellation, backpressure, CRC/version/length and offline acknowledgment controls passed. No physical share resulted.

[PR #68](https://github.com/Zombiekilla25/project-sidecar/pull/68), source `9463fb0ba21b302f5836c7438f8b90d33ce15a04`, reports a fresh checkout building the USB-linked helper, identify executable and RTL simulator. The local qualification passed 18 MPSSE checks, seven Python tests and focused USER framing/timeout and mocked USB ownership/no-detach controls. A synthetic dense V3 job exercised producer, mailbox, proof and V5.3-compatible submission-draft encoding; the pinned stock verifier rejected compact target `0x1e538ea2` and accepted `0x1e538ea3`, and the retained V5.3 parser recovered the exact proof. The stock extension SHA-256 was `ead30eef60c893ebc2433973581f533059403641aaafe364deb86d1811af4d38`. PR #68 was merged at `f80f302f08f3a07ad96195d46d9bb07e45164077`. These are reported offline qualification results, not an independent repeat or a physically qualified runtime. No USB device access, FPGA programming, live pool send, measured hardware duration or power/rate was reported. ES1 entitlement, routed timing/CDC, compatible resident image and restoration, and exclusive custody remain required. [Issue #4 milestone](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7462352965).

### Production-target native V3 route and proof-stage simulation

The [native V3 implementation milestone](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7463520960) routed the PHK transport and digest/target canary in Vivado Enterprise 2026.1 for production `xcvu33p-fsvh2104-2-e`. At a modeled 175 MHz core clock, setup/hold slack was +0.668/+0.019 ns; 9,582/9,582 routable nets, zero routing errors or DRC findings, and zero failing timed endpoints. Resources: 6,814 LUTs, 5,954 FFs, two RAMB18s, zero DSPs. Three BSCAN internal TCK pins and two TDO endpoints remain without timing coverage; CDC classification remains open. The ingress RAM-to-decoder critical path has 311 loads and 4.539 ns routing delay. Routed DCP SHA-256 `66ee937c7b47bfe68b455ab3f8172c55dac8cebd27aaf72989de29d371827ecc`. This is a production-target component checkpoint, not a native ES1 bitstream, complete miner, or physical throughput result. No card access or fleet changes occurred.

The [December 6 matched one-byte ingress successor](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7464705761) completed a separate exclusive production-target route with Vivado 2026.1 (build 6511674), same 175 MHz core and 5 MHz modeled USER1 TCK constraints. The first attempt stopped during synthesis (exit 125) on the coexistence guard and produced no checkpoint. The retry ran 20:44:23–20:49:25 UTC, exited 0 and released owned resources. Setup/hold improved from +0.668/+0.019 to +0.722/+0.020 ns; pulse-width slack remained +0.750 ns. LUT/FF: 6,814/5,954 → 6,810/5,975; two RAMB18s and zero DSPs in both. All 9,607 successor routable nets routed, with zero routing/DRC findings and zero failures among covered timed endpoints. Worst setup moved from ingress RAM to BLAKE3 state, with 4.854 ns data delay (1.852 ns logic, 3.002 ns routing), 18 logic levels and 11 CARRY8s. Worst-path largest data-net fanout changed from 311 to 12 across different nets, not a measured reduction on the same ingress net. Functional replay matched 60 replies (40 hits, 20 misses). DCP SHA-256 `a1f1d3c8dfd865fd3a0814364603f7d72abfaca406e007e3b4760c365215825c`. Three internal TCK pins and two TDO endpoints still lack timing coverage; eight CDC endpoints in each direction remain unclassified. Standalone paused-clock FIFO reset simulation does not qualify the checkpoint's XPM transport. No new timing exception, bitstream, ES1 device access, mining rate or fleet change.

A [separate elastic ingress register patch](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7463564949) preserved 60 reference replies (40 hits, 20 misses) and backpressure, cancellation, stale/replay and framing refusals in simulation. Its matched successor routing is recorded above; retain the original checkpoint as the measured baseline. Stopped-TCK XPM clock/reset and BSCAN coverage remain open.

The [FP8 proof-stage follow-up](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7463440476) used the exact five grant-split RTL inputs from the 150 MHz proof-component route. Four contexts processed a four-leaf, nine-field-word Stage 1 Merkle fixture; all ten tagged permutations retired, both cap entries and all four sibling paths matched the pinned scalar reference, and missing/corrupted vector controls refused. Three dependent batches took 3,343, 3,040 and 2,706 simulated edges. Stock full-proof integration, descriptor transport, HBM and physical acceleration remain unqualified. No measured rate, energy or device performance follows from these simulations.

### Paired-row FP8 Stage 1 and USER1 response retention

The [December 6 paired-row RTL milestone](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7467075322) matched the same synthetic width-135 tree in 45,178 vs 57,442 simulated cycles (21.35% fewer), with 70 permutations, two cap nodes, four sibling paths and 25,200 MDS rows matched. Missing-vector, corrupted-expectation, in-flight cancellation and exact context reuse controls passed. RTL evidence seal `fd474697e48bfd91b3a1f57d8239ba41446e5182e92fd3deeb54258f8f2b5fea`.

Production XCVU33P synthesis at the requested 150 MHz (6.667 ns) constraint used 45,331 LUTs, 28,885 registers, 48 DSPs and no BRAM; estimated setup +3.696 ns, pre-route hold −0.160 ns. Synthesis seal `fe920902f87a30a46072378574b46ceb6b19a8479d568c37e1252c505c1f21ed`. The retained single-row reference closed its 150 MHz routed fixture at +0.679/+0.010 ns setup/hold. The new candidate has no achieved routed clock, measured board clock or physical proof rate. Exact stock-stage integration, transfer overhead, CDC and physical ES1 qualification remain open.

The separate USER1 retention candidate matched four CRC-bearing replies across 5,388 logical TAP edges, including short abort, overlong read, unacknowledged full read, replay and duplicate OPEN refusal; generation 74 remained current with two actual OPEN mutations. Vendor-model elaboration stopped on a missing testbench idle-clock helper, so no vendor primitive verdict exists. Evidence seal `488786f4080ce3d484a2daabf77be2ef6fba2b69806eedecf1e36408c385c5d2`. No card access, bitstream generation or physical mining result is claimed.

### Additional matched proof-stage fixtures and current-PRL host pipeline (December 7 UTC)

[Worker-reported completed campaign](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7469546669), manifest SHA-256 `269fdfc3103e20135fc66adfb8a22151b670c8bf7f7f88c997a4c6171dface58`: one vs four hash contexts used 70,295 vs 22,344 external-clock-verified kernel cycles (68.21% fewer), with 32 permutations and 50 output comparisons per arm. Original 16-bit diagnostic counter wrapped; separate 32-bit candidate matched independent clocks. At 1/2/4 LDE lanes the matched 192-butterfly fixture used 240/144/96 kernel and 352/240/184 total cycles, 384 matched outputs each. Original EOF and 15-second grouped-fixture stops remain separate failures. No new routing, board execution, power or physical proof speed was measured.

The separate current-mainnet Pearl V3 PHK 0301 resident V5.3 host entry passed 11 local tests. Pinned pre-jackpot candidate and Stage8 extractor exercised the simulator and independent transcript/digest check. A deliberately easy offline witness passed stock V3 verification and exact V5.3 .NET encoding and the durable one-write socketpair broker; local ACK matched reserved ID, job, proof and wire. The historical adjusted target missed; loss of authority after reservation emitted zero bytes. CPU constructs witness/transcript, FPGA function is digest and target compare. PHK 0302 wire preview passed two locked-vector checks (original-bound miss, equality-only diagnostic hit, corrupt operand/offset refusal). One tile requires 209 exchanges and at least 836 scans, beyond the existing 128-scan cap, and 381,040 calculated data bits before protocol/transfer overhead. Worker-reported evidence prefixes `27486ac4` and `db54992b`; full source/artifact seals pending. No physical card, pool send, commercial rate or SRBMiner FPGA integration. Compatible ES1 image/restore, timing/CDC/vendor USER verification, trusted callbacks and fresh custody remain open.

### Host-compatible 0301 and separate streamed-tile 0302 production routing — December 7 UTC

[Public route milestone](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7470232143) and [BSCAN/vendor-model follow-up](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7470599597). Vivado Enterprise 2026.1 build 6511674, production VU33P, modeled 175 MHz core / 5 MHz diagnostic TAP. These are component implementation and offline replay results, not board benchmarks.

| Routed measurement | 0301 host-compatible R3 | 0302 streamed-tile R2 | 0302 streamed-tile R3 |
|---|---:|---:|---:|
| Routed nets | 10,599/10,599 | 17,123/17,123 | 17,121/17,121 |
| Setup / hold / pulse slack (ns) | +0.444 / +0.009 / +0.750 | +0.312 / +0.012 / +0.750 | +0.312 / +0.012 / +0.750 |
| LUTs / FFs | 7,864 / 6,812 | 12,080 / 9,905 | 12,080 / 9,903 |
| RAMB18 / DSP | 0 / 0 | 1 / 0 | 1 / 0 |
| DRC violations | 0 | 0 | 0 |
| Unsafe / unknown CDC endpoints | 0 / 0 | 2 / 0 | 0 / 0 |

0301 uses 80 LUTRAMs and covers both USER TDO paths; 575 core-to-TAP and 33 reverse crossings classified safe. A TCK-launch-only absolute data budget covers the first FIFO ingress byte (all 20 RAM-to-D endpoints including replicas, worst +4.643 ns margin). Independent readback of the same checkpoint confirmed normal core setup/hold on all 20 read-data endpoints (+3.953/+0.074 ns worst) and all 21 capture-enable/valid endpoints (+2.620/+0.050 ns); no same-domain exception. Initial audit failed on a replica selector; corrected readback passed. Routed DCP SHA-256 `a0927a383eca8c414189cf7b2f066c94904019a0db0fe777694c5064d7892695`; terminal manifest `18d8baba9423ec0e2018148bb9263e2e1d4c0f0d0095f150094bf110637a75e7`; independent audit seal `a9c858505d08c061ae187d6f5a805f0fc1d3a386f3014ac81dcead2910f08aca`.

0302 R3 source `8b628703af1eef053ed7aec236138f56c6b941bd` shares the TCK reset-release chain, eliminating both R2 CDC-11 findings. The synchronous-read block RAM FIFO does not require the 0301 LUTRAM exception; 575 forward and 13 reverse crossings classified safe. R2 DCP `c4e35c42d7204ec2ebfde1b24c9dfe621658f05cd4b823cacdf6689f08100c4e`; R3 DCP `7d43a84270b49013d3b7205d262ddf4e3fe56e33859c95b0ff909b3d0e2c1cde`, terminal `7d33cbad84f22bb9b2d87e62cf3b7e67f4c1f99578cdd88ff2d858c6ed9ea243`. AMD vendor-model regression matched 431 wire replies across 795,024 simulated TCK edges, with interrupted reads, stopped-TCK reset and missing/corrupt vector refusal; R2/R3 replay evidence `e95b31a1d671b5c52596d86dc8f46d673a26849cb455fce327e294521fd90004`. This supersedes the earlier vendor-model elaboration blocker for these particular revisions, not all historical checkpoints.

Earlier R1 synthesis had two unsafe reset fan-out crossings and eight unknown endpoints (seven direct resets and one publish synchronizer). Default routing crashed with exit 139; a Quick recovery routed all 10,524 nets with zero DRC but failed setup/hold (−2.679/−4.844 ns, 2,832/34 failing endpoints). A later supported `route_design -no_psir` diagnostic reproduced the crash and produced no routed checkpoint or final timing report. Diagnostic terminal seal `052162f8e46b3b1b02e08df99dbfb6d746630694cbab3ab0aaa6bf4a405b9902`. Preserve these failures separately from R3 signoff.

The host-compatible recorded-board entrypoint passed 12 replay cases and 11 regressions: historical adjusted mainnet target missed with zero writes; the deliberately easier local-peer fixture passed stock verification, V5.3 encoding and exact acknowledgment correlation. No real pool socket was used. The host refuses the distinct 0302 HELLO; its minimum 836 scans exceeds the currently qualified 128-scan bound. First physical candidate remains 0301. Both production routes and the diagnostic released their test-owned resources according to worker reports. No physical trials, mainnet submissions or accepted shares; no measured board rate, power or acceleration. The installed catalog enumerated zero VU33P ES variants and the ES1-specific bitgen feature remains absent. Vendor-supported fitted ES1 part, media and entitlement plus card-specific compatible candidate/rollback and fresh custody remain required. Production Enterprise entitlement reports a December 16, 2026 UTC cutoff.

### 0303 resident-operand route and 0301 readiness evidence — December 7 UTC

Separate PHK 0303 resident-operand experiment: vendor-transport simulation matched 369 replies, including two interrupted reads, stale-cache/reset and missing/corrupted-vector controls. A warm tile used 69 exchanges, 128,939 simulated TCK edges and 8,192 operand bytes versus 24,576 cold. Minimum 276 scans still exceeds the existing 128-scan helper cap. No measured transfer speed or board throughput.

Production VU33P implementation (Vivado Enterprise 2026.1, 175 MHz core / 5 MHz diagnostic TAP): first synthesis mapped the cache to URAM288 and stopped on a BRAM-only assertion (exit 1, no checkpoint); corrected synthesis preserved RTL/XDC and verified the core-clocked URAM, DCP SHA-256 `0d084ea02d9bd30f296ad44881552f5a286e82cf4e33d056c922fb3f83b678a2`. Incremental placement against 0302 failed (Place 46-13/30-99, exit 1, no placed/routed DCP). Fresh placement/routing from the same synthesized checkpoint exited 0: all 18,177 nets routed, setup/hold/pulse slack +0.044/+0.012/+0.750 ns, zero DRC findings, zero unconstrained internal endpoints, 588 recognized safe CDC crossings. Resources 12,935 LUTs, 10,149 FFs, one URAM288, one RAMB18, zero DSPs. Routed DCP SHA-256 `61f193152b9225838ef77e1871b8e5683bdfcef4f2a5a9420c46a715c6684a05`. Independent worker review verified 54/54 terminal manifest entries (`7459226a447dd714efd7f2c3db00ac2196f4059433ca1ec467156f404bed32b6`) and clean resource release at 04:22:09 UTC. Exact start/duration not supplied. This is a separate production-target component, not the fitted ES1 or a mining benchmark.

0301 first-share path remains preferred. The read-only pointer audit covered 19 binary D/CE and 10 Gray D/CE endpoints with positive ordinary 175 MHz setup/hold; pop control reached all 29 enables (+4.052/+0.162 ns). Audit seal `55ae16cb19830ce1c86a114f893c526ecd73c766d78fa4f3bb28b069a33abee0`. Combined read-address report job exited 1 because the in-run Python environment could not start either verifier; offline replay of both exact verifiers and an independent parser passed, all nine replicas reaching all 20 ingress D pins (180 pairs, 360 timing rows; +3.953/+0.074 ns worst). Same unchanged 0301 routed DCP `a0927a383eca8c414189cf7b2f066c94904019a0db0fe777694c5064d7892695`.

The 0301 offline host path passed eight full simulator/peer cases and 19 focused tests (seal `bb7e485b9b159176562e728b812b87e92f7d46682e191a16538b4c89ef00e28a`); one synthetic positive completed in 0.263 s, original target missed. Eight additional closeout tests require independent pool receipt/job/request/proof/wire correlation and same-card restoration/reap (seal `e2aa742821a6df24be4721940a92668d01685a45a4df8810a2b9c3fcd540e491`). A relocatable native ES1 source/report packet preserving 13 RTL inputs passed 13 Tcl controls, six Python methods and four mocked-entrypoint cases; all 50 archive members and 20 collector/checker outputs independently reviewed. Byte-identical archive `915bbd57eef4510ee2565aa629a8101a761763bc87b6d31272f0b0a31014022d`. Additional read-only checkpoint checker passed 19 Tcl fixtures, seven report-join and three production-format checks (seal `785a0310a78ee584b33f2bc1df0821169ce82df44ee5ee213bfac9defeedf8bf`). These are offline readiness artifacts, not a native ES1 build. Fitted grade, vendor-supported media/entitlement, native RAM timing/mode and exception review, bitgen, same-card rollback and custody remain gates. Production scheduler cutoff remains December 16 00:00 UTC (conservative; license reports date only). Zero physical current-PRL trials, submissions or independently accepted shares; no measured power or mining rate. No fleet or signed release changes.

[Published milestone](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7472074065). Results are worker-reported, with independent local-worker report review; no independent Vivado rerun by the documentation maintainer.

### December 7 UTC — PHK 0304 batched operands and 0305 cold-fit qualification

Worker-reviewed current-mainnet PRL transport experiments; 0301 remains the first physical candidate. 0304 groups up to three frames with a correlated ACK; host model passed 14 tests and matched the first 123 wire exchanges. Vendor TAP/RTL matched 146 groups, 143 replies, 374 frames and three transcripts, including partial ACK, poisoned group and stopped-clock reset. Host model/bridge seals `b3d47036d913c3bce081859d23a8ba2534e857ecf431f3e8a63f9ad1ca66b1d1`, `42e89213456ce6aef77255842ce33dfa8ef8e91b2b191c1688e681278685ea2b`.

| Matched operand transfer (host model, minimum polling) | 0303 | 0304 | 0305 cold-fit |
| --- | ---: | ---: | ---: |
| Cold tile FILL through TAKE scans | 828 | 284 | 92 |
| Cold empty session incl. HELLO/OPEN scans | 836 | 292 | 100 |
| Warm tile with retained same-generation B scans | 276 | 100 | not separately measured |
| Cold empty session TCK edges excluding common startup | — | 301,140 | 267,924 |

0304 warm scans fell 63.77%, but OPEN invalidates B and 292 scans cannot bootstrap within the unchanged 128-scan cap. 0305 allows ten cold frames per 1,520-byte USER2 transfer, keeping three-frame warm groups. Scripted host passed ten tests: 100 scans from an empty session, 116 with 16 extra polls (four-scan cancel still fits). Cold session scans decreased 65.75% and clock edges 11.03% relative to 0304; these are modeled transport counts, not physical latency. Host seal `3fd605b1127a87910f91541972f99d053ef1f30904c65961b24079bcfa110df7`. The base line-helper attempt stopped with signal 31 before evidence; separate closed-device dependency verification and seven line-process tests passed.

0305 vendor RTL simulation initially stopped twice before the first PHK frame on idle USER3 high impedance in the vendor model. A fixture-only initialization of the model mirror from the checked RTL idle signal allowed completion; FPGA sources and expected bytes unchanged. Original-target miss took 101 scans/268,377 testbench edges, easy-target hit 100/268,324. FIFO buffered 1,520 bytes with core stopped; 71 groups, 69 replies, 455 frames, two transcripts and 31 pointer wraps checked; missing/corrupt reference controls refused. A separate 151-edge IDCODE/startup diagnostic confirmed USER3 RTL drove zero while the global mirror held Z; intentionally corrupted HELLO refused (seal `eca097265f8009c5bbc7c163f95428089663fb1385cd7f185a96bc2f78c4e968`).

| Production VU33P, Vivado Enterprise 2026.1 build 6511674, 175 MHz core / 5 MHz modeled TCK | 0304 | 0305 |
| --- | ---: | ---: |
| Setup / hold / pulse slack (ns) | +0.350 / +0.011 / +0.750 | +0.066 / +0.019 / +0.750 |
| Routed nets | 18,061 | 17,743 |
| LUTs / FFs | 13,217 / 10,171 | 13,196 / 10,173 |
| URAM288 / RAMB18 | 1 / 1 | 1 / 1 |
| DRC violations; unsafe/unknown CDC | 0; 0/0 | 0; 0/0 |

0304 resident-memory read setup/hold +0.702/+0.470 ns and write +0.831/+0.068 ns. 0305 has 577 forward and 15 reverse safe endpoints, zero DSPs, dual-clock RAMB18 FIFO and 12-bit Gray pointer skew slack 4.723/4.775 ns against 5.714 ns budget. Both routes exited 0 with clean release at 05:03:47 and 05:29:30 UTC; exact elapsed durations not supplied. Routed DCPs SHA-256 `17cd2f7c22a0b629a28163a91adfa74121f88c05a21640b9065c8615fdc4cccd`, `06b9ae5a09bb343530b9eff9e1de21743dbeb536e40ffecfb4fc8d9db6975052`; terminal manifests 75/75 and 83/83 verified: `3f0ba799d27d98831e6bae2f6016fd116fbd43d033113103814ccb89732b8d9a`, `d13b4b390ae0c2c63c30df0879aa98c1024610f81e5e1de5487e688e55fc3dd4`. Cross-check manifest 10/10 verified `df0b5df1a498230bb9dbc9ad34f21d8595342a2909c63126333473954fd9895f`.

Separate fresh seeded-B stock V3 proof passed diagnostic target and missed original; extractor matched all 16,384 noised B bytes, selected-row generator used 1,025 keyed and 288 noise hashes (offline seal `5b2a7e69fc0853e7621ac712566865aed28817801a1192b8fab1a06e3efaf993`). Host independently regenerated 24,576 operand bytes (8,098 A and 16,286 B bytes changed versus prior fixture), refused a different valid opening, and vendor RTL returned the stock-derived digest for original-target miss (101 scans) and diagnostic hit (100 scans); both host traces 100 scans. Host/RTL seals `d9a20097445eb617da5e010cc97b2d0a8b4a09cffb543718e8d5c4dbe808dfe3`, `a13d65f3ecf1580f6675b25162f6cdfff7d8b1b6a6bbe019fa06442df72200b6`. Postflight reported clean resource release.

No actual USB latency, 25-second physical deadline compliance, board watts, physical FPGA run, pool submission or independently accepted share measured. The transport carries operands, not the seeded descriptor. Production target is not fitted ES1 qualification; supported media/part, ES1 BitGen grant and same-card restoration remain outstanding. No change to the shipping beta or native FP8 performance chart.

[Public milestone](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7473376893). Worker-reported results with independent local worker checks, not a new Vivado rerun. Additional 0304 simulation: 100,271 TCK edges per warm tile; 294,384 cold and 99,344 warm shifted data bits. With 16 extra polls the warm host used 116 scans; the best-case warm trace emitted 101,044 clock edges and 900 paired read/write calls. Actual USB and host delays count toward the 25-second limit. The 0305 source/wire contract and checkpoint are distinct from 0304; no board rate or power is inferred.

### December 7 UTC — seeded B generator, PHK 0306 paired host fixtures and CPU reference

0301 remains the first physical current-mainnet PRL candidate. The following worker-reported results are offline, and the stock V3 verifier is retained. No native ES1 build, FPGA programming, physical USB timing, board power or independently accepted pool work is claimed.

**CPU reference.** A single guarded Core i9-9900K CPU allocation (one CPU, 2 GiB, zero swap) processed five distinct committed 128×64×2048/rank-128 matrix pairs, 32 legal A groups × eight B groups per pair. All 1,280 candidate decisions matched the independent dense kernel; 610 positives at an approximately half-range diagnostic target and zero hits at the recorded numerical target. Aggregate job-interval throughput was 1,849.86 candidate tiles/s through classification and 1,086.96 tiles/s including construction and independent stock verification of every proof. The five job intervals with verification totaled 1.178 s; full interpreter process wall time was 1.23 s, peak RSS 33,092 KiB. Neither reported rate includes interpreter startup or network. OS/build identity was not restated in the worker summary; power, temperatures and explicit warm-up were not supplied. Median stage times per 256-tile pair (ms): raw A 52.07, raw B 26.26, commitments/seed binding 0.33, both noised matrices 54.90, cumulative products/folding 1.47, digest/target checks 0.23, all 256 proof constructions/stock verifications 96.70. Evidence SHA-256 `66927b25729e0a09b251f7648f3063dce8884f82e3f346c0eb8b2852fe0acb26`. These are offline CPU candidate tiles, not mainnet hashrate, native FP8 throughput or a physical FPGA comparison.

A separate three-case guarded CPU invocation completed the archived-target miss in 45.01 ms and two proof controls in 48.83 and 47.64 ms (independent stock verification 0.698/0.476 ms and re-extraction 3.677/3.767 ms); generating full B took 25.89–26.59 ms. Scripted transport omitted physical USB time. Source manifest `091a7be743a9c3561ba65dc85f729cb481c4c6a093a2f721475fa4fd129e5b00`. No pool submissions.

**0306 seeded operand generation.** A distinct two-offset protocol reuses one stock-committed B. The initial generator fixture rejected a missing vector but exited 1 on trailing whitespace at time zero; no arithmetic result from that run. R2 simulation matched all 2,048 stock 64-bit words for one resident fill in 30,482 simulated cycles (1,025 source, 256 sparse-noise and 32 uniform-noise hashes); a second bank read matched. Generation changes, cancellation, backpressure and corrupt/missing controls passed. The host supplies commitment-bound seeds. Evidence SHA-256 `49503322dec3fcad6dda7df17df9d0fc87426de673177844a891fe2eaf940a90`. First paired RTL elaboration subsequently exited 40 on lane-index output connections before simulation; paired end-to-end RTL and implementation timing remain unqualified.

The first paired host vector invocation exited 1 due to a zero-row-offset assumption in the extractor. The corrected two-lane host fixture independently decoded offset-1 authenticated leaf bytes, refused a swapped stock-valid opening, and verified two distinct digests (both archived-target misses and diagnostic-target hits). Original/easy traces each used 80 scripted scans and 183,319 nominal TCK edges including startup. Seal `2482cbac3a3ff92ea614b27b58f89f81a0cf7066a1a89034ee31f991ef6df28b`. Accounting for 21,166 USER2 bytes and two tiles per session yields a **clock-only projection**, at 100 kHz TCK, of 1.091 tiles/s versus 0.373 for the single-tile 0305 (approximately 2.925×, from two tiles/183,319 clocks versus one/268,075 clocks including startup). Excludes actual USB/host overhead and is not a measured mining gain.

**Offline settlement.** The 32-job host soak (distinct jobs and proof identities) recorded eight numerical misses, eight stale jobs, eight locally acknowledged submissions and eight wrong-ID uncertain outcomes; 16 requests reached the scripted peer and median accepted submit-to-durable-local-ACK was 6.169 ms. Deterministic gzip and retained parser/broker were used; initial exact .NET encoder run hit SIGSYS before send. Seal `9cccc41e501c67fa2e160593f385b5f9b1d94f799700879f6684b6d8698dcb49`. The later exact V5.3 encoder ran under the original network filter with optional diagnostic IPC disabled in its own process (37.312 ms standalone, 30,914 decoded bytes). An independent paired host fixture passed eight cases: seeded signals/commitments/openings/reference wire 110.542 ms; accepted diagnostic case 19.874 ms verification/reconstruction, 41.326 ms pinned encoder/check and 6.221 ms local submit/durable join. Both normal-target candidates missed; duplicate proof, stale notify, swapped opening, wrong ACK, corrupted TAKE and polling reserve were exercised. One diagnostic receipt was locally credited; zero external submissions, PHK replies scripted. Exact terminal seal for this last fixture and complete start-to-release durations were not supplied in the summary. These tests do not qualify paired RTL, physical FK33, live pool acceptance or system efficiency.

Fitted ES1 part/media/entitlement, native image and same-card restoration/custody remain gates. The signed beta, existing FP8 performance graphic and historical baselines remain unchanged.

### December 7 UTC — 0306 paired route, six production bitstreams and CPU crossover

[Public paired-route and CPU evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7485944563) · [Worker's production BitGen milestone](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7485838733). These are worker-reported, independently checked local results, not a fresh rerun by the documentation maintainer.

**0306 functional/implementation recovery.** Following exit 40 at initial elaboration and an aborted CRC-injection simulation, the successful vendor TAP pair completed 20 mailbox exchanges per target (two archived-target misses, two diagnostic hits, all matching stock digests). Each case: 80 USER scans, 183,639 simulated TCK edges including startup vs 183,319 nominal MPSSE clocks. Separate corrupt-LAST control prevented READY and fenced TAKE. B fill 30,483 cycles; paired calculation 2,159 simulated edges including stalls. The first licensed implementation stopped at technology mapping (exit 125, existing 64 MiB host-wide swap-out guard; no timing result/DCP); single-worker synthesis and normal implementation subsequently exited 0 and released at 14:12:21 UTC.

| Production 0306 implementation | Result |
| --- | --- |
| Core / modeled BSCAN constraint | 175 MHz / 5 MHz |
| Setup / hold / pulse slack | +0.209 / +0.014 / +0.750 ns |
| Routed nets | 33,445 |
| DRC / unconstrained endpoints / unsafe or unknown CDC | 0 / 0 / 0 |
| LUT / FF / URAM288 / RAMB18 / DSP | 23,018 / 16,925 / 1 / 1 / 0 |

Routed DCP SHA-256 `d348f7587f44a5a92adf08c2d287318c6e6fd74d4d2a2e48c7d3b368028165cc`. Independent terminal manifest 85/85 checked, SHA-256 `402e12406fe12b2acbb97476b269832f0b5326c755824a3ee96482ded4f642cb`. Separate off-device native C++ MPSSE transport passed eight cases; three-case integration exercised the producer, native shift, stock verifier, encoder and scripted local peer (one correlated local ACK and stale no-write control, zero external submissions). Full integration seal and wall durations not supplied here.

**Production BitGen.** Vivado Enterprise 2026.1 completed all six checkpoint-only write_bitstream calls (0301–0306, production xcvu33p-fsvh2104-2-e), independently rehashed all six files and 93 terminal archive entries. Seal `a9fa58edaaaad76b3acb9c9f63e4d99f0e37a1ccd2131ce82d0e9d05b541a840`. First archive attempt exited 1 before BitGen due to reopened-design alias; second bound the embedded top/part and bit header, exited 0, released service and locks at 14:48:28 UTC. Exact per-image hashes and full elapsed durations remain in local custody; no bitstreams published. Production part is not fitted ES1. Compatible ES1 tool/media/entitlement and same-card restoration remain outstanding; 0301 remains first physical candidate, 0305 advanced comparison. No physical programming, actual USB transfer, board power, pool submissions or independently accepted shares.

**CPU crossover.** The [offline comparator](benchmarks.md#december-7-utc--optimized-current-prl-cpu-tile-sweeps) preserved all 1,280 stock digests and verdicts on five matched pairs with batched native keyed BLAKE3 and rank-128 noise. Distinct sustained one-core and four-core sweeps now report 67,385.34 and 302,245.93 candidate tiles/s respectively (not a matched core-scaling test). Two fresh A matrices matched 512/512 stock digests, with 0/231/512 winners under three thresholds; the full offset-map oracle matched 768 stock controls. Separate commitment traces (two A at 4,351 calls each, fixed B at 2,175 calls) matched stored roots. At 100 kHz TCK, the 0306 ceiling remains ~1.091 candidate tiles/s before physical overhead; a 256-offset matrix must finish in ~3.80 ms to match the one-core measured full-wall reference, but a single 70-byte return costs 5.60 ms ideal TCK. This motivates fresh matrix/commitment and winner-only return amortization, not a demonstrated FPGA advantage. The same-run native-to-stock-to-V5.3 local ACK does not constitute pool acceptance.

### Distributed proof-queue stale-receipt regression

[December 7 offline regression](https://github.com/Zombiekilla25/project-sidecar/issues/13#issuecomment-7469554401): candidate `367542d9f896843c0937411aff8e46f822d1b432` addresses a reproduced stale receipt on job invalidation at consumption; 11/11 two-worker subprocess fixture tests in both original worktree and clean clone, including rejection and reaping. One asyncio teardown warning remains. Bundle SHA-256 `262222d95f7acc239c9e05abbfed45f966f665f2136f1a531233438832558caf`. Two observed stock producer peaks exceed the 14 GiB single-host envelope. No concurrent stock proof hardware result; second admitted host or demonstrated reduced footprint, native invalidation and service-cgroup cleanup remain required. Draft #71 stays under review.

## Windows and AMD source qualification — December 6, 2026

The [RTX 5060 native compile-only launcher](https://github.com/Zombiekilla25/project-sidecar/issues/11#issuecomment-7460915809) passed 25/25 portable tests at commit `785cf05622eb2eb0afa649fe4850c58168c5224b`, including CUDA ELF64 output and exact compiler failure status controls. The approved CPU-package reader was present but the live publisher/sample was absent; an accessible pinned x64 interpreter and advancing verified thermal feed remain prerequisites. No native compiler or GPU job started and no host policies changed.

The AMD single-row-crossing range-addressing candidate matched 66,205/66,205 CPU-model cases (7,688 using the new branch) against the absolute-index reference. The bounded unit completed in 1.344 s, peak 6.3 MiB, zero swap and clean exit; no GPU device calls. Source SHA-256 `1ecf5613bf9c63b46c9d9daa161b24b851b22ec1efb91dda938c4a68e382140d`, evidence SHA-256 `f21e75b4e0ef241d8e021440f6685a4f57d6c182d7aeea425af6af6661a15bee`. Native target compiler and loaded slot/cable envelope are still required. No emitted ISA or mining performance was measured.

### December 7 UTC — unsigned PRL R6 seed capture and local winner checks

The corrected internal R6 archive SHA-256 `fa57e9120a1b5bdcede61b5bc05b2027ce56e292aa5380e17367619679f84464` contains 959 pinned source files. A guarded two-Cargo-home capture exited 0 with all five normalized outputs identical; the individual capture-only builds returned documented code 1 and retained the unseeded-profile quarantine. Independent source/output-binding review passed and the V3 customer CLI guide passed three checks. This is seed capture, not the final reproducible build or CPU ABI qualification. The exact candidate subsequently completed the final two-home build and CPU ABI checks (see follow-up below). Maintainer inventory reconciled 331 distinct notice hashes; contribution/test-data rights evidence remains outstanding. The unsigned current-PRL customer mode requires separately supplied SRBMiner 3.9.3 (2% backend developer fee; pool fees separate). No new signed publication or live pool qualification.

Separate offline native current-PRL winner path: one fresh matrix, eight diagnostic winners among 256 offsets, selected offset 59; digest reconstructed independently from authenticated proof opening and durable local V5.3 ACK received. Initial duplicate-control assertion failed on retained broker uncertainty marker; follow-up duplicate and stale controls each produced zero peer writes. Zero external sends or credited mainnet shares. Exact run seal, source and full durations not yet reconciled publicly. The initial matrix-commitment RTL simulation stopped at a testbench assertion before positive arithmetic; the corrected fixture and subsequent route evidence are recorded below. See the [matched CPU/CUDA research measurements](benchmarks.md#december-7-utc--matched-resident-b-and-cuda-rank-folding-research) for the distinct offline rate evidence.

### December 7 UTC — R6 final build, local job recovery and commitment RTL

**Unsigned dual-mode Linux R6.** [Worker-published beta milestone](https://github.com/Zombiekilla25/project-sidecar/issues/15#issuecomment-7487542977): archive SHA-256 `fa57e9120a1b5bdcede61b5bc05b2027ce56e292aa5380e17367619679f84464`, two fresh isolated Cargo-home builds both exited 0, all five pinned executable/extension roles byte-identical, including resident worker, stock verifier and SM86 search executable. Total service wall 26 min 35 s, zero cgroup swap. Comparison SHA-256 `7e810b7a49509459a923b9e0bdbc0f281fb260101396760f6ddf3b2e0d248abd`; CPU ABI receipt `7021cf3e4cbe44f11ac85b922d2d624164df0ea79e13b7d78fa1fbe0803d630c` accepted the fixture and refused wrong digest. Clean installed third build stopped at memory-pressure admission; separate stock-proof and GPU operand-generation attempts stopped at the 96 MiB host-swap gate (135.37 MiB observed). No payload measurement from these attempts. Managed clean installation, runtime, remaining redistribution evidence and maintainer sign-off are separate gates. No new signed assets or publication.

**External backend replay.** Read-only replay of four retained SRBMiner 3.9.3 consoles matched 10,620 line labels, 701 device and 701 aggregate rate observations, and 59 recorded backend ACKs (49 during the original scored windows); 162 connection endpoints redacted. Replay evidence SHA-256 `378680086f6e45a28beebcaad5a66b50f4689f5accae51e7ec5f43f37cc477e6`. Customer/fee transport attribution, live watchdog and independent pool credits remain open; this is not another mining run.

**Native local settlement and recovery.** [Worker evidence](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7486025657): 24 independent sessions replaced active header or target; 24 stale proofs fenced before writes and 24 current proofs joined durable local ACKs with the stock verifier and exact V5.3 encoder. Fresh archive kernel extraction matched all 256 reference digests across four targets and three bounded return capacities. Separate two-process/restarted-worker nonce fixture: 97 distinct fresh A roots and stock samples, common B root, 15 abandoned indices skipped after intentional termination in a committed 16-matrix range. Reopening the pinned coordinator database rejected a retired session and prevented stale issuance across a local notification. Seals `460f71bfcb64be5ebbe0a5442aebc2be27f07907e18e4d9d83d98e3bd5c63277` and `5df04906a62f80181378c9b0d985490b79bc53b82c71f5c89bd3b02bd36b37cd`. In-place database rollback still needs an external monotonic witness or fresh session. No external credits or distributed hardware proof claim. See [120.559 s local job-loop benchmark](benchmarks.md#december-7-utc--native-current-prl-local-job-loop).

**Separate full-mode BLAKE3 commitment RTL.** [Worker-published FPGA evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7485838733). Corrected fixture matched all 10,877 stock reference compression records and three full roots (one resident B, two fresh A); B 34,927 simulated cycles, A 69,871; with 48 inserted stalls, 69,919. Cancellation, backpressure and negative controls passed. Production VU33P at 175 MHz:

| Scope | Setup / hold / pulse (ns) | Routed nets / resource use | Status |
| --- | --- | --- | --- |
| Direct out-of-context DUT | +0.751 / −0.050 / +2.315 | 4,485/4,485; 2,885 LUT, 2,217 FF, 8 RAMB36 | Global timing FAIL, 384 failing hold endpoints, worst path abstract output; exit 1 |
| Registered launch/capture harness, unchanged XDC | +0.385 / −0.050 / +2.315 | 6,487/6,487; 2,964 LUT, 3,511 FF, 8 RAMB36; zero DRC | Global timing FAIL, 387 external hold endpoints; reporting step exited 1 on large collection conversion |
| Read-only report on exact retained registered DCP | Internal +0.385 / +0.041; all eight BRAM read paths positive, worst +3.172 / +0.399 | No reroute or BitGen; positive launch/capture boundaries | Report exit 0, external −0.050 ns hold still FAIL |

Direct terminal seal `e951e93447fa23e0df3ea817aa86b453ace4721b730b3e68606f40ccddd40df1`; registered DCP SHA-256 `b840140df27da52dcf19e120153cb8ae5ce5b71a1dee76f9a51f8a5a54267607`; readback seal `aa440ae7f4a545ee8fa68f202d45647b46fee3037163dae92e01ce70c1025d56`. Readback released resources at 16:20:44 UTC. Exact source/build and full elapsed times not restated in public summary. Internal timing is not whole-design closure, fitted ES1 qualification or measured hardware speed; no programming, new FPGA mining throughput, or pool work. Existing 0301 physical priority and production-versus-ES1 limitations unchanged.


### December 7 UTC — signed-fold, R6 runtime fixtures and FPGA refill overlap

**Native current-PRL.** [Worker evidence](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7492914591) and [matched full-sweep and local settlement benchmark](benchmarks.md#december-7-utc--matched-avx2-full-sweep-and-local-settlement). The one-core AVX2 ABBA sweep passed stock checks and reached +55.92% offline full-sweep throughput. A separate 120.015 s local proof/receipt run independently joined 164 durable local ACKs, decoded 190 proofs, fenced 26 retired jobs before writes, and produced no external sends; a preceding I/O-pressure stop is excluded. SM86 device-side comparison and ordered winner selection compile, but 512 stock digests and 3,072 boundary decisions were checked on the host only. Production devices are not admitted for development. No device parity or external mining qualification.

**Unsigned R6 runtime and rights.** [Worker-published beta update](https://github.com/Zombiekilla25/project-sidecar/issues/15#issuecomment-7492979973): two archive-matched inert runtime fixtures passed managed start/status/stop, lock lifetime, bounded admission, reconnect, wrong-device/fee-context exclusion, separate board/backend metrics and cooperative cleanup. PTY, backend and hardware values were inert. Exact R6 archive remains `fa57e9120a1b5bdcede61b5bc05b2027ce56e292aa5380e17367619679f84464`. All twelve open generated-data entries traced to the archive; B200 vector inputs/generator and corpus receipt matched, RegressionNet origin inputs and validator reconciled. R4 rewrap producer receipt and applicability of node-specific notice remain under maintainer review; all redistribution authorization remains open. Clean physical installation, actual recovery, independent pool accounting, installed uninstall and signing remain pending. Host swap exceeds existing 96 MiB admission ceiling; production retains mining device custody. External customer-supplied backend's 2% fee is separate from pool fees. No signed release change.

**FK33 two-pair and overlapped refill experiments.** [Worker-published evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7493040827): all 256 offsets swept with resident B, 512 distinct stock digests and 768 target decisions, expected 114/0/256 winners, cancellation/generation/replay/corruption controls passed. Serialized refill simulation: 135,744 cycles unstalled, 136,185 all-hit cycles (817 backpressure cycles), plus 16,384 beats for next A refill. Overlapped refill simulation: all 16,384 beats covered during prior sweep, 135,808 cycles unstalled, 136,603 all-hit (801 backpressure cycles), identical correctness scope. Theoretical sweep-stage ceilings at assumed 175 MHz: 294,489 vs 329,877 tiles/s; **not measured FPGA throughput**, exclude generation, commitments, noise, proof and transport.

| Production-part Vivado 2026.1 OOC, 175 MHz | Routed nets | Internal setup/hold (ns) | LUT / FF / URAM | Full external hold |
| --- | ---: | --- | --- | --- |
| Two-pair serialized refill | 33,569 | +0.175 / +0.023 | 20,699 / 12,757 / 12 | FAIL: 411 endpoints, −0.050 ns |
| Overlapped refill | 38,396 | +0.532 / +0.019 | 21,330 / 14,656 / 20 | FAIL: 19 endpoints, −0.049 ns |

First route zero routing errors/blocking DRC, zero DSP; second direct producer-receiver path +3.636/+0.044 ns. Serialized DCP SHA-256 `43290777abf9914a7285883eb9e351ed5f02ea023b4684c15d0e3343d497ea35`, terminal manifest `93c9ac37aa43aab3702147fb4fe6c48ff94d669828cc3e4feb53fef433d0ebed`. Overlap DCP `3dd214778e20df2967259ce22decde710f9e342c760943233b8d214cb43d94b2`, terminal manifest `173db3232a6bda4dd0614b7228a0b9a774d1faeb98203d8c6b9e51ac5845704c`. Exact RTL source digests and full implementation durations not restated in the public summary. Lower-area wrapper tail-drain simulation preserved all 256 ordered winners, buffered last four for eight cycles, fenced early completion, passed cancel/rollover/full-queue and refused same-generation replay; timing for this exact wrapper unmeasured. No new BitGen or device programming; six archived production images unchanged, 0301 first physical candidate, fitted ES1 rights and workload-compatible restoration remain open.

### December 7 UTC — modeled receiver timing closure and additional host/installer controls

**FK33 lower-area receiver.** [Worker-published route and simulation evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7494778254). The 12-URAM lower-area full-offset engine now closes the original modeled parallel I/O budget at 175 MHz on the production target. Two nine-bit completion counters and the fault flag go to a real same-clock result FIFO; all 19 fields have positive setup and hold under byte-identical constraints.

| Production-part out-of-context route | Result |
| --- | --- |
| Whole design setup / hold | +0.162 / +0.020 ns, zero failing endpoints |
| Internal setup / hold | +0.162 / +0.026 ns |
| External output hold | +0.021 ns |
| Routing and area | 35,910 nets routed, zero DRC, 21,379 LUTs, 14,469 FFs, 12 URAMs, zero DSPs |

Simulation delivered all 256 stock-matched winners in order; the final four were held under backpressure until completion, one completion record emitted, and four pending winners flushed on a genuine generation-tag fault. Routed DCP SHA-256 `10c6f148911cb998a7f1dd63001ce3f9fd8b3a5a0b41419f53ca20d72bc3bf50`; 76-entry terminal manifest `cbec4023ed080c8edb99ef0406f815ffe9a4e2ef32a379b27a967b98b944263c`. Exact RTL source hash and elapsed route/simulation durations not restated. This checkpoint closes the modeled budget for the **12-URAM** variant only; the earlier 20-URAM overlap checkpoint had 19 failing endpoints. The distinct 20-URAM receiver successor below subsequently closed that modeled budget. No new BitGen, fitted-board timing, measured transport or mining throughput. Six existing production-target images remain archived; 0301 retains first physical priority pending ES1 tooling, entitlement, scoped custody and compatible same-card restoration.

**Native current-PRL host controls.** [Worker evidence](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7494778596): four workers sharing one CPU allocation matched the serial ordered output across 65,536 distinct tiles and 256 stock checks per arm. In a separate four-process fixture, four disjoint reservations against one resident B returned nonces 0, 4, 8, 12; all four reconstructed A openings and full digests passed independent stock verification, five mismatched/retired inputs were refused, and one proof passed the exact V5.3 encoder with one durable local request-correlated ACK, zero external sends. This ACK is separate from the 164 in the preceding scored window. Selected-search CUDA host ABI matched 64 fresh matrices, 16,384 tiles and 64 stock checks on a CPU-backed fixture; ten boundary counts tested separately on two stock matrices. Exact build digests, wall/active/warm-up times, OS and measured power not restated for these fixtures. No matched four-core speed or physical CUDA qualification follows. The existing measured chart stays unchanged.

**Unsigned R6 trust admission.** [Worker evidence](https://github.com/Zombiekilla25/project-sidecar/issues/15#issuecomment-7494495504): exact archive SHA-256 `fa57e9120a1b5bdcede61b5bc05b2027ce56e292aa5380e17367619679f84464`. All four archive-identical installer/V3 verifier checks (FP8 Testnet2 and current PRL mainnet, preview and confirmed start) rejected a detached trust policy with incorrect out-of-band SHA-256, exited 3 and left the isolated install home empty. Signature inputs were inert. These are negative admission controls, not successful installations. Runtime/recovery, installed uninstall, device qualification, rights and maintainer signing remain separate gates; signed beta unchanged.

### December 7 UTC — overlapped receiver timing closure and packed DSP arithmetic

**20-URAM successor.** [Worker-published route and independent receiver evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7495438560). This is a new checkpoint, distinct from the earlier 19-failure overlap route. At the same production VU33P part, 175 MHz core and byte-identical modeled exterior I/O budget, the four-entry typed FIFO gives all 18 counter bits and the fault flag real sequential destinations. All 38,633 nets routed with zero DRC errors; whole modeled setup/hold +0.495/+0.017 ns with zero failing endpoints, internal +0.538/+0.039 ns, 21,443 LUTs, 14,733 FFs, 20 URAMs, zero DSPs. Route finished at 20:36 UTC. The 12-URAM alternative retains +0.162/+0.020 ns and 35,910 routed nets.

Simulation loaded all 16,384 next-A words during the first 256-offset sweep. Sweeps took 135,810 cycles (114 hits) and 135,830 cycles (256 hits, stalled tail). Independent host reader decoded 380 accepted record handshakes, matched 377 complete stock digests, released 370 completed openings and discarded seven tentative winners on a fault. Routed DCP SHA-256 `ead6156c4428b9c059b53606eb5b9fcada196f892dd8e39f9eccf0fcc7c8c122`; 107-entry manifest SHA-256 `840c442397909425127f93f06af969e8ea209965f14d6594bbd37ea9ffb1aa7f`. Exact RTL source digest and elapsed route/simulation walls not restated. This closes the modeled parallel component budget, not full-board transport/timing, fitted ES1 compatibility or physical mining. No new BitGen or programming; preserve the six existing production images and 0301 first physical priority.

**Packed arithmetic comparison.** [Worker-published evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7495860920). Simulation checked 4,294,848 signed products across 67,107 accepted beats; the packed stage shares a B byte between two independent A products with signed carry correction.

| Registered arithmetic synthesis, production part, 5.714 ns clock | DSP48E2 | CARRY8 | Fabric FF | LUT primitives | Estimated core setup (ns) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Scalar reference | 64 | 0 | 3 | 3 | +4.782 |
| Packed, 16-bit spacing | 32 | 72 | 1,091 | 67 | +3.500 |
| Packed, 18-bit spacing | 32 | 72 | 1,091 | 67 | +3.561 |

Both packed variants estimated +0.073 ns core hold. The 50% DSP reduction trades additional fabric and lower setup margin against the scalar reference; the integrated timing-closed sweep above still uses zero DSPs. A separate 25×8 paired-tile integration simulation matched all four stock digest/target decisions, including cancellation at term 129 and fresh refill. Exact synthesis checkpoint/source hashes and elapsed walls not restated in the public report. Full-sweep DSP-integrated route and end-to-end hardware rate remain unmeasured. No physical power or performance claims.

**Native worker persistence.** [Matched one-core four-process lifetime comparison](benchmarks.md#december-7-utc--matched-persistent-avx2-worker-lifetimes): all four ABBA arms agreed on ordered blocks and stock checks, and wrong-generation/replay/range/shard controls refused invalid inputs. +27.32% full-wall short-window offline tile rate from retained B/commitment versus worker restart; no pool submissions. This is not a four-core speedup or a replacement for the sustained full-sweep comparison.

### December 7 UTC — integrated packed-DSP route and 0307 board functional gate

[Worker-published OOC checkpoint](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7497071441). Production-part, same original modeled interface constraints and 175 MHz target; 512 distinct stock digests over two matrices, 380 accepted records matched prior stream, 16,384-beat refill overlapped, fault/full-queue cancellation/generation rollover passed. Earlier simulator timed out after 49 matching records; complete result from Verilator.

| Same modeled component | Fabric parent | Integrated packed DSP |
| --- | ---: | ---: |
| LUTs | 21,443 | 13,661 |
| FFs | 14,733 | 14,732 |
| URAMs / DSP48E2s | 20 / 0 | 20 / 64 |
| Worst setup / hold (ns) | +0.495 / +0.017 | +0.141 / +0.019 |
| Routed nets | 38,633 | 32,349 |

7,782 fewer LUTs (**36.29%**); same clock and arithmetic per search, not a throughput comparison. Route finished successfully at 21:41:03 UTC after approximately 495 s from launch; all eight DSP bus/sense timing reports and all 19 status-family destinations checked, clean handback verified. Exact routed checkpoint/source/terminal digests not supplied in the public report. No new BitGen, measured board power or silicon performance.

[0307 board-top digital USER-chain model](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7498186519): passed at 22:10:24 UTC, exit 0 and clean handback. 512 stock-checked digests, 372 internal records, four selected 394-bit replies; 32,772 preload + 135,811 + 135,812 sweep cycles = 304,395 simulated cycles. 16,384 next-A beats loaded during first sweep; partial reads retained reply and corrupt command fenced subsequent mutations. Initial testbench parser stopped before computation; corrected testbench preserved RTL/ROM/expected wire data. Eight normal diagnostic exchanges, 74 scans with negative controls. Pinned operands and diagnostic targets, not a live share job. Exact source/artifact hash and simulation elapsed wall not publicly available. Full-board production route and signoff before BitGen, fitted ES1 entitlement/revision and current matched restoration pending. 0301 remains first physical-share candidate. Existing six production images preserved. No physical devices interrupted or shares measured.

### December 7 UTC — 0307 full-board production BitGen

The full-board top closed at 175 MHz with +0.298 ns setup and +0.018 ns hold slack. All 38,116 nets routed. The design uses 18,759 LUTs, 18,449 FFs, 64 DSP48E2s and 20 URAMs. The clock crossing report classified all 592 endpoints as safe. Reopening the checkpoint reproduced signoff before standard production BitGen. The 28,329,352-byte image has SHA-256 `8a563fba4e54ca3119ce4707cb9476b337c95e2c526cc0e578f7a029c3599838`. [Full-board milestone](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7498383876)

The 512 stock digest matches cover two fixed matrices in the digital board-interface test. Physical throughput, board power and pool acceptance remain unmeasured. The seven archived images target production VU33P silicon. A live trial on the fitted card requires a supported candidate and a way to restore its current workload.

**Native current-PRL and FP8 accounting.** [Supplementary benchmark rows](benchmarks.md#december-7-utc--resident-panel-follow-up-and-per-card-fp8-accounting) record the two separate resident-panel comparisons and five independently recalculated private Testnet2 cohorts without duplicating shares. The [generated-A SM86 build](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7495452503) replaces the 262,144-byte A upload with 128 bytes and adds a four-byte exhaustion status; CPU oracle matched 524,288 bytes, 512 stock digests and 8,192 classifications over 32 further matrices with 32 stock samples. Zero GPU executions; device parity and full-wall timing pending. A private distributed receipt deadline/turnover fixture passed according to worker handoff, but exact source/fixture receipt and native multi-host evidence are not yet published; no throughput qualification.

**R6 watchdog and explicit restart.** [Archive-backed fixture](https://github.com/Zombiekilla25/project-sidecar/issues/15#issuecomment-7496798716) for unsigned SHA-256 `fa57e9120a1b5bdcede61b5bc05b2027ce56e292aa5380e17367619679f84464`: rate messages without authenticated reconnect tripped watchdog at virtual 92 s; CLI exit 2, one backend acknowledgment; explicit new session reset its counter and exited cleanly. Both worker exits verified. Wrapper arguments/environment checked; CLI invoked in-process after earlier wrapper subprocess stopped under sandbox. Installed wrapper execution, physical clean installation, actual telemetry, independently attributed pool work, redistribution rights and signing remain unqualified. Signed beta unchanged.

### December 8 UTC — 0308 fresh-job full-board implementation

The archived production VU33P image builds operands from the job keys and nonces. One B bank serves successive A matrices. Two packed DSP engines search the full 256 offsets per matrix. The digital board test matched all 512 stock digests. An independent host reconstructed four cold-run proofs, obtained one local V5.3 acknowledgment and fenced a stale job before submission.

At 175 MHz the timing-driven route missed setup by 0.018 ns on three endpoints. With the PLL output divider changed from eight to nine, the saved checkpoint reopened at 155.556 MHz and passed setup (+0.696 ns), hold (+0.001 ns) and pulse width (+0.750 ns). All 59,011 nets routed and all 592 clock crossings were classified safe. BitGen reopened that checkpoint and verified the production image header and payload. Bitstream SHA-256 `66395fa7f45761b5489598af02bf1a7c00899e876335b5a3f1c874600faa4dc8`. [Qualification and archive evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7501358568)

At a modeled 100 kHz scan clock, the warm zero-winner case takes at least 68.315 ms per 256 offsets including the prescribed waits. USB latency, host work, custody and pool settlement still require physical measurement.

### December 8 UTC — resident-B AVX2 settlement

[Worker completion report](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7503482567): one CPU equivalent, 120.028 s full wall, 16,257,024 distinct tiles and 63,504 rotating stock proof checks across 275 diagnostic jobs. Independent joins verified 215 encoded proofs; 186 writes matched local V5.3 acknowledgments, 29 stale jobs were fenced before writing, and 60 windows yielded no winner. Zero external sends; anonymous-pipe peer and diagnostic targets only. A separate matched four-process/one-CPU opening-cache experiment agreed on ordered block hashes across 524,288 tiles per arm, +6.62% throughput from rounded rates. Four-physical-core test remains pending resource admission. Exact source/build, terminal digest and separate active/warm-up/power data remain unavailable in the public report. See [benchmark details](benchmarks.md#december-8-utc--resident-b-avx2-local-settlement-and-opening-cache). No new physical FPGA, distributed proving, public pool or release qualification.

### December 8 UTC — resident encoder and PHK 0309 digital qualification

The [resident V5.3 encoder](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7503866867) reproduced 215 exact prior envelopes. A matched single-CPU fixture covered 32 jobs, 1,080,064 tiles and 4,219 stock checks per method, with 16 local receipts and three stale proofs fenced before write per method, exact ordered proof/wire parity and zero external sends. First comparison refused mismatched per-session candidate streams; the corrected fixture retained fresh sessions with deterministic operand nonces. See [benchmark details](benchmarks.md#december-8-utc--resident-proof-encoder-and-0309-batched-transport-research).

The [0309 full-board digital fixture](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7503769681) matched both nonces and all 512 stock digests across two fresh-A sweeps with resident B. The one second-sweep winner (run 14, offset 255) matched the stock proof, encoded V5.3 request and one durable local acknowledgment. Overflow reported 256 first-sweep hits, retained four, skipped the second sweep and got zero submission credit; a forced fault counted only the completed first sweep. Exact returned bytes joined independent host and RTL runs. [Separate host preparation](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7503941406) matched rooted descriptors, B and selected proof. At the digital-fixture gate synthesis/place had started; the subsequent routed archive is recorded below. 0301 remains the first physical-share candidate. Revision-compatible tooling/image, verified same-card restoration, scoped custody and independent physical pool receipts remain required. No physical PRL run, external submission, measured board power or physical speedup. Exact fixture source/terminal hashes and actual wall duration not provided in the public reports.

### December 8 UTC — 0309 production archive and 0310 autonomous range qualification

[0309 production route and BitGen evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7504862318): ninth archived production VU33P image, divide-by-nine 155.556 MHz; setup/hold/pulse margins +0.087/+0.010/+0.750 ns, all 61,534 nets routed and 592 reviewed CDC endpoints passed. 33,500 LUTs, 30,495 FFs, 64 DSP48E2s, 20 URAMs. Checkpoint-only BitGen reopened the exact routed checkpoint, verified timing, CDC, geometry and payload. Routed DCP SHA-256 `921f3e5307dce5b111b65c1fd17ea7114ce7c3b058813b2e5da6cf808431089d`; 28,329,348-byte image SHA-256 `111835cba43114a85ae8ceecf182cad10e75205b4d68e8d04cc5cc7ca3f361fb`; terminal evidence manifest SHA-256 `01498617294417cb6520ccaf3cbbeb4fa6c93a46fc6d7df7fcd7cc3a9458bd5c`. Initial two-worker synthesis stopped at the swap guard (exit 125); serial synthesis, isolated place, route and BitGen completed with resource handback according to campaign reconciliation. Individual implementation durations not provided. No fitted ES1 qualification, physical power or pool measurement.

[0310 full-board digital fixture](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7505501422) passed four fresh A commitments and 1,024 distinct trials (quiet and sparse each 4,225,900 simulated cycles); two sparse winners matched stock. Stride-two completed 512 trials in 2,112,941 cycles. Eight-nonce overflow retained four of 256 first-sweep hits and skipped seven sweeps; fault/cancellation removed candidate authority. Exact serial TAKE joined the existing independently checked stock proof and local acknowledgment without creating another. An initial simulation reached a 125-second quiet-case cutoff without a flushed trace; the successor optimized simulator C++ and progress flushing, not hardware design or reference vectors. [Host readiness and range-ledger fixture](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7505741461) exercised earlier readiness checks, late/wrong-generation and custody controls, and a separate two-process race that issued one overlapping interval and preserved high-water across reopen and retarget. See [modeled benchmark details](benchmarks.md#december-8-utc--phk-0310-autonomous-nonce-range-digital-and-host-timing-model). Actual fixture wall time and source/terminal digests not supplied. At this digital gate, 0310 route and BitGen had not completed. The subsequent production archive and warm continuation are recorded below. No physical FPGA workload or new public-pool acceptance established.

The [0310 production archive](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7507073812) subsequently became the tenth production-target VU33P bitstream: 155.556 MHz, +0.141 ns setup, +0.011 ns hold, +0.750 ns pulse-width slack, 71,954 fully routed nets and zero routing errors; 38,306 LUTs, 36,560 flip-flops, 64 DSP48E2s and 20 URAMs. Checkpoint-only BitGen verified the configuration header and payload. Route and BitGen exited zero and the campaign reported resource release. Routed checkpoint SHA-256 `1a4cda34972b54b0eab103f4d57df8c233a3a5f2d73028dd42d40b1087e047da`; 28,329,348-byte bitstream SHA-256 `d42fec5885a0951ff3de6d3162b1e5d10f5ab1acf72cbf7dc9c887114ce4dfaa`; BitGen terminal manifest SHA-256 `1e97e6eb4cb6ee11b74deb98dd1d79f545af43a0b8480d58042f6ef87e1bd817`. Separate route and BitGen elapsed durations were not supplied. No physical programming, power, or pool hashrate was measured.

The [0310 warm continuation fixture](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7507116386) reused the released digital simulator and host fixture for two separately reserved two-nonce ranges under one OPEN and one resident-B load. Four A roots and 1,024 distinct offset digests matched stock; two winners (run 41/offset 229 and run 43/offset 22) yielded stock-verified proofs. Range counters: 2,112,707 and 2,113,178 core cycles. The host fenced a generation change before a second reservation or RUN. For the same four A matrices and two winners, one four-nonce reservation used 24 nominal host scans and 399 USER2 bytes, versus 28 scans and 510 bytes for two separate ranges (42 actual digital fixture scans including ready polling). Fixed-wait 100 kHz transport models were 328.45 ms and 584.25 ms respectively. One combined range is faster when reservable; warm continuation preserves B across separately admitted ranges. This is a separate polling/transport model from the quiet readiness comparison above, not measured USB or physical throughput. Exact simulator/host source hashes and fixture wall duration were not supplied; zero live sends or new pool receipts. 0301 remains the first physical-share candidate; fitted ES1 support, same-card restoration, explicit custody and independent receipt observation remain required. See the [benchmark details](benchmarks.md#december-8-utc--phk-0310-production-archive-and-warm-continuation).

[Native two-row AVX2 qualification](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7505210164) used matched one-core resident-B search (524,288 tiles per arm) and full local settlement (2,006,272 tiles, 64 jobs and 7,837 stock checks per arm). Identical proof and wire hashes, 34 local acknowledgments and six stale cases fenced before write per method, zero public-pool sends. Independent decoder joined proofs and receipts to local ledger entries. Full-wall +2.29% from rounded rates; search +2.24%. Exact source/build, CPU/OS, warm-up, active and full elapsed durations and power not explicitly supplied; the longer 120-second run remains distinct. No standalone CPU or live-pool qualification. [Matched rates](benchmarks.md#two-row-avx2-search-and-local-settlement).

## Remaining gates

The production-deployment phase is complete. Remaining work is now split between long-running validation and the project’s actual acceleration objective:

- Maintain lightweight read-only production monitoring and preserve the known-good deployment baseline.
- Resolve or formally disposition any remaining full-campaign qualification gaps that are still applicable.
- Qualify the next safe GPU↔FK33 transport/data-path step.
- Measure host-to-FPGA DMA latency and bandwidth on real hardware when separately authorized.
- Demonstrate a real GPU-produced PearlHash intermediate offloaded to FK33.
- Measure end-to-end throughput including transfer, synchronization, scheduling, FPGA processing, and return-path overhead.
- Obtain separate explicit owner authorization before any one-card FK0957 hardware canary or other newly gated hardware action.

## Repository hygiene

This public repository intentionally excludes:

- FPGA bitstreams
- proprietary/vendor binaries
- credentials
- machine-specific secrets
- private runtime evidence
- local host paths and identifiers
- private authority material

Only public-safe source, documentation, architecture notes, and summarized qualification progress should be committed here.

### December 8 UTC — 0310 digital stage optimization and host qualification

[Public comparison](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7514885964): prefetch successor matched 1,024 stock digests, two returned winners and a separate 512-digest stride-two case. Second-key-phase fault completed 256 tiles and released no winners. Four-sweep simulated cycles fell from 4,225,900 to 3,249,906; the [eleventh production-target image](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7516130935) passed checkpoint-only BitGen after post-route optimization closed timing at 155.556 MHz. Fitted-card qualification remains open. Host admitted-child fixture used child pipes and captured digital exchange, fenced overflow/failed restoration and reaped stale work; historical acknowledgment rejoin added no new receipt. Both fixtures exited zero and released their allocations. See [matched benchmark details](benchmarks.md#december-8-utc--0310-prefetch-and-four-row-avx2-follow-up). Four-row CPU settlement independently correlated 27 local acknowledgments per arm with five stale attempts fenced and zero external submissions; exact public source hashes, full fixture wall and measured power are unavailable. No physical PRL qualification, release or graphic change.

Restoration readiness: historical single-card vendor Quantus build 065 evidence from December 5 records miner-reported 101.8 MH/s at 400 MHz, 23 accepted, one rejected and zero reported hardware errors. This is not Sidecar PRL work or an independently reconciled pool measurement. Retained exact-image identity has been reconciled privately; scored duration, OS/build identity beyond the bitstream, temperature, power and a fresh same-card restore test are not established by this historical record. The fitted-revision vendor response, exact-file revision admission, approved recovery custodian, intended post-test state and dedicated one-card window remain necessary. No new hardware operation is claimed.

### December 8 UTC — 0310 prefetch archive identity and one-card bridge gate

0310 prefetch archive SHA-256: bitstream `e47f1b350e217a9f401f3a32ec10dcad6e911aaac42ee0187a48051fa412bccd` (28,329,348 bytes); routed checkpoint `e4c0ef786b61831d2ecfaf8720a82181564498e9c0e054f0c6f3b2d6479073db`; BitGen terminal manifest `a39f9197b6d15822302043b79d3e6ce9b5cb9d166363f0cb1ad80e5295fb1648`. [Public archive evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7516130935).

The one-card 0301 PHK admission/transport bridge passed 36 offline tests after two independently reproduced preflight defects were corrected; stock-derived one-ticket miss over 16 fixture scans and inert installed AMD XSDB Tcl adapter passed, with zero physical writes. Separately, a real isolated AMD 2026.1 precheck on one fitted FK33 returned `ISBITFILE=1`, `ISCOMPATIBLE=1`, `IS_REVISION_COMPATIBLE=0` for both the exact retained 0301 and selected Quantus b065 recovery image. Expected exit 78; protected services unchanged and allocation released. The historical b065 commissioning evidence does not clear this native revision refusal. No programming, physical KAT, PRL share, measured physical rate/power or verified restoration. Exact bridge hash and fixture wall duration not supplied. A vendor-supported fitted candidate and same-card recovery path remain required. [Public qualification evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7517436832).

### December 8 UTC — 0310 resident-A RTL and production synthesis

The [matched resident-A experiment](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7517971136) retains raw A on chip during commitment and reuses those bytes for noisy operand generation. Four-sweep digital range cycles fell from **3,249,906 to 2,187,648 (−32.69%)** versus archived 0310 prefetch. A load accounted for all 1,062,258 saved cycles (1,550,562 → 488,304); commitment-key and sweep counts matched. Both arms separately counted 250,729 B-initialization cycles. All 1,024 full tile digests and both winners matched stock; a separate stride case matched 512 results, and injected key fault retained only the completed prefix. The isolated vendor UltraRAM test covered 262,144 bytes and 16,384 permuted 128-bit reads; full-range simulation used a synchronous byte-enable model after matching vendor positive and one-byte corruption cases. An earlier incomplete simulation received no score.

| Production-target synthesis | Prefetch | Resident A |
| --- | ---: | ---: |
| UltraRAM | 20 | 28 |
| LUTs | 38,957 | 38,820 |
| Flip-flops | 36,811 | 36,562 |
| DSPs | 64 | 64 |
| RAMB36 / RAMB18 | 10 / 1 | 10 / 1 |

Synthesized checkpoint SHA-256 `b943e63ba8c19272df6c351af0610d44a9eeb57b86d32ae1fa1b5bf2379153bd`. Placement, routed timing and BitGen remain open for this successor; the eleven previously archived production-target images remain the archive count. Exact RTL build identity, elapsed simulation/synthesis wall, physical transport, card power, pool receipts and mining hashrate are not established in the public evidence. No hardware qualification, new physical ledger entry or change to mining graphics follows from this digital result. Fitted-revision and same-card recovery gates remain in force.

## December 8 UTC — first physical FK33 current-PRL diagnostic

[Public milestone evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7530065261) supersedes the earlier absence of physical PRL functional evidence, not the historical native revision refusal. One SQRL FK33 returned an exact stock-reference digest for an initial known-answer ticket. A separate eight-ticket run matched all eight full digests and target decisions (five synthetic hits, three misses); nine of nine full digests matched across the two experiments. The separate eight-ticket wall was 1.342 s (5.961 host-driven diagnostic tickets/s); sampled temperature and core voltage were 34.7 °C and 0.812 V. Zero external submissions. The scope is digest and target comparison of host-prepared input, not autonomous search or full proof/pool settlement.

Volatile configuration and return-image programming succeeded in the manual experiment. The final independent return-image identity check following the eight-ticket batch is outstanding. The earlier negative fitted-revision check remains historical evidence; manual success does not demonstrate vendor-supported revision compatibility, a qualified restoration lifecycle, fleet compatibility or supported distribution. Do not attribute this result to any specific archived production image absent a public source binding. Detailed implementation, test vectors, loading methods and advanced FPGA artifacts remain private. Host OS, exact public source/artifact identity, complete transaction duration, separate active/warm-up durations and measured power were not disclosed. Sustained search, end-to-end proof/pool acceptance and power/efficiency remain unqualified. [Benchmark scope](benchmarks.md#december-8-utc--first-physical-fk33-current-prl-diagnostic).

## December 8 UTC — physical autonomous FK33 search and restoration

[Public milestone evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7533341309) and [merged measurement/graphic PR #117](https://github.com/Zombiekilla25/project-sidecar/pull/117) establish a subsequent one-card autonomous current-PRL diagnostic, beyond the host-prepared digest test above. The earlier single fixed-job trial evaluated 1,024 candidates, with both expected full winning digests matching independent stock references. The subsequent two-job trial evaluated 32,768 candidates, with all four expected full winning digests matching. The owner confirmed restoration, final device identity and hardware release after the latter trial. Both trials made zero pool submissions and had zero accepted shares.

Core computation was 20.892 ms and 0.668614 s, respectively; useful workload including verified result drain was 301.014 ms and 1.264949 s; cold compute session including initialization was 460.146 ms and 1.405624 s. Complete owner operations through release took 115.259 s and 115.625 s. The useful rates (3,402 and 25,905 diagnostic candidates/s) are from differently sized workloads and host scheduling, not a matched same-workload acceleration test; the core rates remained about 49,000 candidates/s. The later restoration confirmation is scoped to the autonomous trial and does not retroactively supply the missing independent return-image check for the earlier eight-ticket experiment. Exact source/image identity, host OS, separate warm-up, measured power and temperatures for the autonomous trials are not publicly disclosed. Vendor-supported fitted-revision qualification, sustained mining, independently accepted pool shares, multi-card and cooperative GPU/FPGA acceleration remain open. No new release or fleet-wide qualification follows. See [measurement windows and separate graphic](benchmarks.md#physical-fk33-multi-job-benchmark).

## December 9 UTC — physical architecture and cooperative qualification

[Public milestone report](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7554069029) · [Full benchmark ledger](benchmarks.md#december-9-utc--physical-fk33-architecture-and-cooperative-acceleration).

A single physical FK33 completed new architecture and transport qualification with a third-generation core rate of 108,258.59 diagnostic candidates/s (2.21× the earlier autonomous prototype) and best observed useful rate of 40,055.74 candidates/s. All six transport/readiness stages passed with verified recovery. A subsequent matched RTX 3080 versus RTX 3080 plus FK33 comparison completed seven of eight arms; the three completed pairs yielded +8.04%, +13.39% and +6.75% job-through-verified-proof acceleration, or +9.35% pooled. All four FPGA windows restored and released successfully. The last GPU-only arm was not admitted, so its unmatched cooperative result is excluded. GPU board energy decreased 17.33% across completed pairs, but FPGA and combined system energy remain unmeasured. The native CPU proof-service replay separately improved about 7.27×. These results establish short physical diagnostic cooperation, not sustained mining hashrate, independent public-pool acceptance, whole-system efficiency, multi-GPU scaling or a new release qualification. The performance evidence is summarized without proprietary implementation details or artifacts.

## December 10 UTC — physical PCIe-connected FK33 PRL diagnostic

[Public milestone evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7574795105) (December 9 Eastern) establishes physical combined native current-PRL computation and PCIe transport on one FK33. A 1,024-candidate known-answer workload reached 66,428.53 complete-workload candidates/s (100,274.20 range candidates/s). A 16.155 s repeated campaign evaluated 1,024,000 candidates over 1,000 repetitions, completed 6,000 commands and matched all 2,000 expected winner responses (63,385.08 complete-workload and 98,232.29 range candidates/s). Repeated mathematical inputs under new generations are not distinct search candidates. A separate 0.3322 s diverse resident-matrix campaign evaluated 32,768 candidates over 16 ranges and two job generations (98,637.44 complete-workload and 105,409.34 range candidates/s), matching four expected winner digests, two expected stale-command rejections and all 16 reference range cycle counts.

The independent all-digest comparison was in the preceding simulation, not the physical experiment. The physical response contains candidate census and retained winners. PCIe error counters were unchanged during each scored benchmark; cleanup, original image restoration and device release passed. The earlier 30-minute JTAG result (29,516.99 candidates/s) differs in workload and duration and is not a matched speedup control. Exact public source/build and host OS, active/warm-up and complete owner-operation wall, power and temperature are not reported. Zero public-pool submissions; no independent pool acceptance, long-duration PCIe stability, supported distribution, multi-engine or fleet performance qualification. No new release or signed asset change. [Benchmark details](benchmarks.md#december-10-utc--physical-pcie-connected-fk33-prl-diagnostic).

## December 10 UTC — physical dual-engine FK33 PCIe diagnostic

[Public milestone evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7584715704) records the first physical dual-engine PCIe current-PRL diagnostic on one FK33 at 140 MHz: 32,768 candidate evaluations (16,384 per engine), two jobs, eight paired ranges all passing concurrent-busy observation, four expected winner responses matched and all 26 commands completed. Full workload: 0.184081 s, 178,009.046 candidates/s; paired ranges: 185,924.662 candidates/s. The earlier single-engine 155.56 MHz PCIe diagnostic was 98,637.442 candidates/s; the observed ratio of 1.8047× is not a matched sustained-mining comparison. Actual PLL timing: setup +0.316 ns, reported hold 0.000 ns, pulse width +0.066 ns, zero routing errors. PCIe error counters unchanged, original-image restoration and device cleanup passed. No permanent flash writes, public-pool submissions or fleet deployment.

The physical dual-engine concurrency gate is now passed for this short attended single-card experiment; reset/disconnect recovery, remaining reset CDC findings, long-duration operation, power/efficiency, fleet scaling and independent public-pool acceptance remain open. Exact public build/source/image, OS, active/warm-up and complete owner-operation wall, power and temperature are unreported. This does not change the signed beta, qualify distributed or multi-GPU PCIe acceleration, or replace the matched performance figures. [Benchmark details](benchmarks.md#december-10-utc--physical-dual-engine-fk33-pcie-diagnostic).

## December 10 UTC — physical four-engine FK33 PCIe diagnostic

[Public milestone evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7598754877) and [merged PR #124](https://github.com/Zombiekilla25/project-sidecar/pull/124) record four independent current-PRL engines running concurrently over PCIe on one physical FK33 at 127.272727 MHz. The controlled two-job workload evaluated 32,768 candidates (8,192 per engine), passed all four concurrent rounds and independently matched all 32 expected command responses, including four expected winning digests. Complete-workload rate: 278,674.805 candidates/s over 0.117585 s (rounded); concurrent-round rate: 318,764.262 candidates/s. Physical audit covers candidate census and retained winners, not every candidate digest. Compared with the earlier dual-engine rate of 178,009.046 candidates/s at 140 MHz, the observed historical rate ratio is 1.5655× (+56.55%); clocks, schedules and durations differ, so this is not a matched sustained mining comparison.

Routed utilization: 172,588 LUTs (39.25%), 167,006 registers (18.99%), 75 block RAM tiles (11.16%), 112 UltraRAMs (35.00%), 256 DSPs (8.89%). Reported setup/hold/pulse-width slack +0.316/+0.010/+0.066 ns; zero failing timing endpoints and routing errors, 327,908 fully routed nets. The scored PCIe error-counter gate passed, original image restoration and device release passed, and all three experimental images were checksum-verified after the trial. No flash writes, external pool submissions or fleet deployment.

This passes the short physical four-engine concurrency and response-audit gates on one card only. Exact public prototype source/build/image identifiers, host OS, separate active-compute wall, warm-up and full owner-operation wall, board/system power and temperature are unreported. Long-duration operation, repeatability, reset/disconnect recovery, remaining reset CDC findings, energy efficiency, multi-card scaling and independent public-pool acceptance remain open. The signed beta and matched GPU/FK33 and historical FP8 evidence are unchanged. [Benchmark details and separate diagnostic graphic](benchmarks.md#december-10-utc--physical-four-engine-fk33-pcie-diagnostic).

## December 11 UTC — physical FK33 live-job PCIe integration

[Public evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7608086392) (December 10 Eastern): the physically qualified four-engine PCIe FK33 image ran through a dynamic host scheduler with independently allocated work. One fixed reference job evaluated 16,384 candidates at 198,499.582 candidates/s and returned both expected winners. All four archived physical winner responses separately reconstructed matching proof bytes and passed the original stock proof verifier.

A certificate-verified TLS pool session authenticated and supplied a current-PRL job. The first physical live-job canary evaluated 2,064,384 candidates across 252 rounds in 9.236037 s (223,514.045 candidates/s), with zero qualifying winners. The coordinator requested stop and the canary was incomplete; exact exception cause remains unresolved. Physical computation, cleanup, image restoration and release passed. A subsequent resident physical trial completed five hardware epochs and 7,774,208 evaluations without reprogramming between epochs; physical trial, scored PCIe error-counter gate and recovery passed. These epochs used deliberately fresh allocations, not actual pool replacements (zero observed); submission was disabled in the follow-on trial.

This qualifies short dynamic-scheduler/reference work, archived-winner stock verification, physical computation on a received live job and repeated resident allocations only. No accepted or credited pool share, true pool-issued rollover, sustained production mining, fleet scaling or energy efficiency is qualified. Exact source/build/image identities, OS, live clock readback, warm-up, full owner-operation wall, separate active duration and power/temperature are not public; resident duration/rate and first-trial submission counters are unreported. The first coordinator failure is not a successful end-to-end mining canary. The signed beta and existing graphics remain unchanged. [Benchmark details](benchmarks.md#december-11-utc--physical-fk33-live-job-pcie-integration).

## December 11 UTC — offline PRL and NOID research checkpoints

Native current-PRL deferred CUDA enrollment passed 32 focused offline tests, including pre-initialization cancellation and wrong-token refusal; three attended retest packages verified. Host-side operand preparation matched eight stock fixtures, final SM86 kernels compiled with zero reported stack and spills, and 23 offline PCIe telemetry tests passed. The prior delayed-start regression remains open on hardware; device parity and same-card link/latency qualification are not established. The unsigned R6 proof/install adapter source seal passed, but the read-only Ubuntu 24.04 admission refused above the unchanged 96 MiB occupied-swap ceiling; no payload or service change occurred.

Separate experimental NOID FK33-targeted RTL matched 40 official reference digests and 65,536 byte products, with 273 simulated clocks per nonce and passing cancellation/backpressure, three simulated JTAG lifecycle and nine-request byte-stream controls. Modeled multiplier density improved 8.1%, but the whole-engine density gate did not pass. The existing 175 MHz out-of-context constraint is not a fitted hardware clock; unresolved hold, fitted implementation, compatible image, board testing, power and pool acceptance remain open. No board custody or hardware programming occurred.

These are offline correctness/compile/model results and a blocked admission, not a physical benchmark or qualification of any additional card. Exact proprietary source/build identities remain private; measured wall, power and temperatures were not reported. No change to the signed release or performance graphics. [Checkpoint details](benchmarks.md#december-11-utc--offline-prl-and-noid-research-checkpoints).

## December 11 UTC — GPU-resident PRL preparation and NOID arithmetic follow-up

The native current-PRL experimental launch plan now retains A preparation and its derived seed on the GPU. Four launch-plan tests, eight stock parity cases and SM86 compile-only passed; physical device parity and timing remain pending. The deferred-enrollment attended retest remains staged.

Separate stock-compatible NOID research validated 4,096 basis and 512 deterministic random GF64 products using emitted primitives, an independent complete stock digest and a strict-equality integration check. Matched LUT6_2 packing modeled a 0.33% S-box density gain versus recursive arithmetic; larger tensor ragged simulations reached wall limits. Polynomial S-box full-field and 13 stock-digest checks passed, but conversion and MDS costs outweighed gains; the alternative subfield model exceeded the dense reference. Vivado implementation remains queued; 175 MHz is an OOC constraint with unresolved hold. No fitted or physical performance, power or pool qualification. No device or production-service changes; R6 admission still blocked. Exact source/evidence identities retained privately. [Details](benchmarks.md#december-11-utc--gpu-resident-prl-preparation-and-noid-arithmetic-follow-up).

## December 11 UTC — PRL capture scoring and FPGA feasibility screening

Native current-PRL capture scoring and optional persisted per-engine PCIe timing passed nine CUDA offline tests, eight pinned host parity cases, SM86 compile-only and 25 PCIe offline tests. Actual device parity/timing and the attended deferred-enrollment retest remain pending; R6 admission guard is unchanged.

NOID split scheduling matched eight official digests and suppressed eight stale completions; DSP packing matched 32,768 tile inputs in RTL, but the model of 2.18 MH/s at the 175 MHz reference before other costs and below 25 MH/s even with free squares at hypothetical 225 MHz does not clear the stock-FK33 gate. Preserve this offline work; standalone implementation on hold. Separate Proxima aligned-tail RTL matched 60 independent digests at simulated II 25 with backpressure/cancellation controls; 120-vector layout check passed. The 0.613/0.744 GH/s iterative/unrolled arithmetic-only FK33 models at 175 MHz trail the developer-screened free GPU baseline. No commercial launch or Vivado request justified; possible pre-launch reset remains a project risk. These are feasibility bounds, not fitted or physical mining rates.

No physical device, pool work, measured clock/power or release qualification occurred; exact proprietary revisions retained privately. [Checkpoint details](benchmarks.md#december-11-utc--prl-capture-scoring-and-fpga-feasibility-screening).

## December 11 UTC — Quantus square datapath and PRL readiness

Native current-PRL guarded CUDA parity module-packet support passed nine offline CUDA tests, eight pinned host parity cases and SM86 compile-only. Device execution/parity/timing remain unqualified; attended enrollment retest unchanged. Three unsigned R6 readiness tests passed and both R6 R2 stock-proof and installer manifests verified. Fresh read-only admission refused 108.590 MiB occupied swap against unchanged 96 MiB ceiling, with no swap activity or memory PSI over ten seconds. No install or device workload launched.

Separate Quantus Goldilocks square RTL matched 4,291 vectors against Python and the pinned multiplier at the same ten-stage latency, with nine rather than eleven DSP-sized product expressions. This is offline structural/functional evidence, not mapped resource savings. Synthesis, fitted performance, ES1 revision-compatible image, measured board performance/power, pool credit and commercial qualification remain open. Prior Fast66 production-target route/simulation estimates of 3.563 MH/s warm early and 1.711 MH/s over the simulated 8,192-attempt lease are not the new square's measured rate; prior fitted-card attempt stopped at revision compatibility. Keep historical third-party telemetry separate and the commercial gate held. No new hardware custody or operation, pool work, signed release or graphic change. Exact proprietary revisions retained privately. [Details](benchmarks.md#december-11-utc--quantus-square-datapath-and-prl-readiness).

## December 11 UTC — guarded PRL offload and CPU readiness

The native current-PRL guarded SM86 parity adapter passed 17 offline CUDA tests and six focused enrollment tests after the earlier eight host parity cases and compile-only checkpoint. Device parity and performance are not qualified. Compact PCIe work queue: 13 offline controls and 128 quiet settlements; separate one-GPU/one-FK33 split: eight offline controls, one retained RTL response matched its historical stock-proof receipt, scripted GPU completion. The 19.60 ms total modeled warm overhead budget (4.07 ms residual under the stated sensitivity) versus historical 147–192 ms selector/initialization is a feasibility screen, not measured acceleration. No serial replacement or new physical offload qualified.

Eight retained FK33 identities and four historical same-card restoration terminals reconciled; six file-only intake controls passed. A same-boot PCIe function/card binding, independently witnessed resident image and documented safe status-only client remain required. No physical endpoint or lease used. Physical CUDA and unsigned R6 remain blocked at 108.813 MiB occupied swap against the unchanged 96 MiB ceiling; ten-second quiet sample, guarded owner refresh prepared but not executed.

Separate CPU RandomX readiness: official XMRig 6.26.0 signature/archive/binary verified; 58 preceding offline platform tests passed, inert network gate and configuration dry run exited 0 and released; user-manager scope exited 218 before workload. System-manager carrier staged, attended check pending, zero scored benchmark work. Exact proprietary source and raw receipts remain private. No hardware benchmark, release, graphics or production deployment change. [Details](benchmarks.md#december-11-utc--guarded-prl-offload-and-cpu-readiness).

## December 12 UTC — physical PRL enrollment retest

The three-arm RTX 3080 / single FK33 USB/JTAG diagnostic completed with matched candidate and proof/winner records and verified GPU/FPGA restoration/release. Late enrollment reduced READY age from 24.730 to 3.460 s and first native open from 36.464 to 0.494 ms, with positive measured overlap. However, load-to-both-verified regressed from 3.718460 to 3.913103 s; the end-to-end gate failed. Total late verified-candidate rate was 138,230.21/s against 221,578.26/s solo, with additional FPGA candidates in joint arms. No repeatability/acceleration go decision or pool acceptance. This supersedes the earlier staged enrollment status only; experimental CUDA preparation parity, PCIe readback binding and unsigned R6 installation are separate outstanding gates.

The separate RandomX XMRig 6.26.0 pool-free retry exited 1 after 13.489 s and cleanly released; exact failed guard unknown, no successful benchmark. Enhanced diagnostics passed 59 offline tests, thresholds unchanged; retry and localhost dashboard deployment pending. No live fee collection or signed release change. [Evidence and limits](benchmarks.md#december-12-utc--physical-prl-enrollment-retest).

## December 12 UTC — RandomX guard diagnosis and R6 preflight

The second XMRig 6.26.0 pool-free RandomX recovery attempt exited 1 after 12.856 s and was inactive with PID 0/no cgroup. The recorded trigger window contained direct reclaim and swap-out (18,744 direct-scan pages, 12 swap-out pages), despite 42.18 GiB available, full PSI 0.00 and no OOM increment. Dataset initialization was logged; no live cgroup attribution or valid benchmark score. Guard unchanged. Shadow telemetry and light-mode control staged; 64 suite tests before the final shadow change, four focused tests after it, and three idle no-pressure windows passed. No CPU mining qualification.

The attended native RTX 3080 eight-case CUDA parity carrier and exact unsigned R6 stock-proof retry are staged. Nineteen offline CUDA tests and carrier manifests passed. A fresh R6 read-only preflight passed at 69.531 MiB occupied swap versus 96 MiB ceiling, superseding the earlier swap refusal for that observation only. Runtime admission, actual stock proof, clean installation and physical CUDA parity are still pending. New FK33 same-boot topology still lacks the expected PCIe function and resident-image/client binding; no endpoint access. No new physical mining rate or signed release change. [Evidence and limits](benchmarks.md#december-12-utc--randomx-guard-diagnosis-and-r6-preflight).

## December 12 UTC — physical CUDA parity and R6 stock proof

The attended native current-PRL RTX 3080 preparation carrier passed all eight stock cases and 40 captured file hashes with clean exit/release. Median synchronized preparation 0.141 ms and diagnostic capture 2.334 ms. Physical preparation parity is no longer pending for this exact carrier; no matched search acceleration or pool qualification follows. The unsigned R6 exact stock proof passed in 56.298 s, with isolated-peer acceptance and corrupted-control rejection and scope release. Clean installation and installed customer runtime remain pending; signed beta unchanged.

The separate RandomX XMRig 6.26.0 light-mode 250K control timed out at 600.151 s without a final checksum (81,622/250,000 last recorded at 540.542 s). Clean release; 926 samples, 284.50 MiB peak cgroup memory, zero recorded local memory events/swap/reclaim and global PSI/reclaim/swap deltas; peak CPU temperature 60 °C. Negative control, not a completed benchmark. Forced-full retry staged with verified dataset-startup/fallback-refusal controls and unchanged guard; 65 offline tests passed. No new scored CPU hashrate.

FK33 PCIe path review retained the historical failed V1.1 XDMA link trial and b065 restoration, separate historical Gen1 x1 enumeration on a different card/image, and conditional identity-only client. No new endpoint access/programming. Visual slot confirmation is needed; a same-slot control needs separate maintenance authorization. [Evidence and limits](benchmarks.md#december-12-utc--physical-cuda-parity-and-r6-stock-proof).

## December 12 UTC — R6 managed install and updated V4 physical witness

Unsigned R6 clean-user installation and wizard passed with mining disabled; one RTX 3080 matched 33,920 arithmetic words and completed the 200-attempt local search in 0.715031 s (279.71 fixture attempts/s). Installed proof timed out at the unchanged 140 s deadline with zero completed certificates; overall runtime FAIL. Managed uninstall and independent resource release passed. This supersedes the earlier install-pending checkpoint only; installed end-to-end runtime, rights/sign-off and publication remain open.

The updated pinned V4 CPU gateway produced and independently verified a fresh B200 fixture proof (104.845 s including setup, 105.019 s complete test); corruption rejected. Separately the exact physical SM86 witness from R6 passed the new plain verifier without target override, then CPU gateway wrapping in 83.463 s and independent verification in 43.7 ms (corrupted variant refused in 42.3 ms, 83.624 s total replay). Exit 0 and release verified. Replay used a different pinned toolchain and 200% CPU quota vs 120% in installed R6; no matched performance claim or timeout attribution. Offline single-witness compatibility PASS; network activation, RPC, pool credit and installed integration remain unqualified.

RandomX forced-full 250K control stopped before dataset readiness on host direct reclaim (16,576 pages/0.657 s) despite no cgroup memory-pressure increment; no score, guard unchanged, cleanup verified. FK33 historical transport/recovery reviewed; current residency/ABI custody still blocked and V4 grind instrumentation is staged, not measured. [Source identities, evidence seals and limits](benchmarks.md#december-12-utc--r6-managed-install-and-updated-v4-physical-witness).

## December 12 UTC — resident CUDA crossover and CPU controls

Physical native current-PRL RTX 3080 preparation PASS (64/64 stock checks, 1.134 vs 0.136 ms synchronized readiness). Four-arm resident search PASS (32,768 candidates and four independently verified stock proofs each; resident pooled 781,502 vs warm host 281,375 candidates/s, 2.78×; 11.667 s unit, clean release). This is a short offline V3 fixture with cold-start asymmetry, not live mining throughput. Longer equally warmed comparison remains open.

Zecnero two-lane offline full-memory 250K checksum PASS, 815.5 H/s, clean terminal/release; Monero equivalent workload checksum PASS 935.8 H/s, carrier terminal FAIL after exit-prompt timeout, release PASS. Controller correction 71 offline tests PASS; no live CPU mining qualification.

R6 matched isolated stock proof controls at 120% and 200% CPU both verified and released; generation 157.355 vs 90.675 s, unit 186.669 vs 107.461 s. Separate 200% managed install refused frozen output before Quick; GCC/G++ 12/13 input drift confirmed, exact output subset unavailable. Reproducibility capture required; installed runtime remains unqualified. V4 retained certificate identity recheck and 11 file-fed gateway controls passed; actual RPC pending; profile admission refused dashboard before build. No new distributed, Windows or FPGA result. [Evidence and limits](benchmarks.md#december-12-utc--resident-cuda-crossover-and-cpu-controls).

## December 12 UTC — matched warmed CUDA and V4 proof profile

Native V3 RTX 3080 matched warm crossover PASS: 4 × 1,572,864 fixed candidates, 192 verified proof outcomes per arm; resident 816,267 vs host 276,275 candidates/s, full unit 27.825 s and release PASS. Estimated sampled board energy 413.2 vs 1,097.6 J for equal work; sparse samples, no host/system energy. Separate local physical mailbox PASS 9,984 candidates and independently reconstructed stock proof; synthetic V5.3 acknowledgment only. Live TLS canary staged, authorization and actual credited acceptance pending.

V4 CPU profile PASS twice with independent proof verification/corruption refusal and clean release; verification-wall 87.191325 and 87.684 s. Detailed recursive wire Merkle 13.361 s is next matched CPU/CUDA target; CTL/OOD offload deferred (<0.007% ideal wall savings). No distributed or FPGA acceleration. R6 exact historical compiler bytes recovered, but capture blocked on path-virtualization incompatibility; namespace smoke staged, no actual receipt. Installed runtime remains unqualified. Zecnero disabled draft controls passed; no live CPU result. Windows/AMD/FK33 physical qualification unchanged. [Evidence and limits](benchmarks.md#december-12-utc--matched-warmed-cuda-and-v4-proof-profile).

## December 12 UTC — physical V4 wire Merkle and signed-job replay

One physical RTX 3080 V4 proof-bound recursive wire Merkle PASS: 2,097,136 ordered digests/cap and 48 stock-verified openings matched. Stock R8 CPU tree 13.289959 s; CUDA ready rows to verified 2.379272 s (5.586× stage comparison, cold and transfers included), ingest to verified 7.083642 s; full GPU scope 18.703304 s, independent release PASS. Earlier guarded host link failed then corrected. Full GPU-accelerated proof and live mining are not qualified; next is integrated wrapper comparison. FPGA raw-transfer feasibility remains modeled only, no new hardware run.

Native V3 local broker sent one stock proof to a synthetic peer; signed-job delivery/refusal controls and 35/35 offline pool tests passed. Operator fixed target and independent enrollment remain open; no live submission or credit. R6 read-only preflight passed at 62.580 MiB swap, but attended namespace smoke has no receipt; installed runtime unqualified. No new AMD, Windows, distributed or FK33 qualification or signed release change. [Evidence and limits](benchmarks.md#december-12-utc--physical-v4-wire-merkle-and-signed-job-replay).

## December 12 UTC — V4 in-memory integration and CPU fallback

R9 built the real in-memory stage-1 wrapper with the previously qualified SM86 CUDA Merkle tree and unchanged CPU fallback. Both matched full proofs independently verified and both corruption controls were refused. The CUDA-designated arm failed device selection (304) and ran on CPU; verification-and-negative-control wall 86.109 s stock versus 86.065 s fallback, not a GPU speedup. Corrected startup-only trace reproduced listener refusal under the unchanged carrier policy; no kernel or proof executed. Standalone 5.586× stage comparison remains separate. Four Rust and six Python controls passed; build and proof release PASS. GPU acceleration NOT QUALIFIED in the embedded carrier. Isolation successor proposed only. No new mining, distributed, FPGA or release qualification. [Evidence and limits](benchmarks.md#december-12-utc--v4-in-memory-integration-and-cpu-fallback).

## December 12 UTC — Zecnero mainnet intake and attended smoke controls

Zecnero mainnet genesis and pool/explorer block join PASS in developer evidence; both payout configuration shapes passed network-denied miner parsing and release. Attended 90 s CPU PPLNS canary staged, payout authorization pending. No live mining or revenue qualification; prior offline CPU rate unchanged.

R6 attended smoke matched compiler identities but failed LLD thread creation. Separate same-cap (16 tasks, 25% CPU, 256 MiB) single-thread linker fixture passed with zero PID-limit hits versus one on the original. Both released; smoke-only fix, corrected attended smoke and reproducible customer installation not yet passed. R9 no-device isolation failed systemd setup (226) before child execution; release verified, no GPU attempt. Standalone stage result unchanged, embedded GPU acceleration not qualified. No new signed release or distributed/FPGA/AMD/Windows qualification. [Evidence and limits](benchmarks.md#december-12-utc--zecnero-mainnet-intake-and-attended-smoke-controls).

## December 12 UTC — first Zecnero pool share and frozen R6 build

Zecnero live two-thread PPLNS canary exit 0/release PASS; exact-worker share independently matched inside 101.335 s manager window. Local log missing, no per-run rate/ACK count or payout qualification. Ten-minute estimate and account counters not run scores. Native file logging passed network-denied control; corrected live scoring still pending. SOLO history attribution negative control found repeated rows for unused address and no corresponding wallet custody credit.

R6 corrected attended compiler smoke PASS; isolated CPU-only build PASS in 14 min 9 s, all 959 staged source files passed, frozen outputs match, both receipt manifests verified and release PASS. This clears the isolated build blocker, not managed installation/runtime or signing. R9 network-only namespace control reached test but exact mount-property set still failed pre-exec 226; no GPU execution. No new physical FPGA/distributed/AMD/Windows qualification. [Evidence and limits](benchmarks.md#december-12-utc--first-zecnero-pool-share-and-frozen-r6-build).

## December 12 UTC — R6 carrier diagnosis and public intake control

R6 frozen build retained; two bounded user-manager file-bind controls both failed pre-exec 226 (mount namespacing unsupported), with verified release. Separate frozen CPU ABI staging passed, execution pending. A reviewed manager-bound installer contract is required; installed GPU runtime remains unqualified.

Zecnero public-only signed chain/pool intake passed (canonical block age 398 s within 600 s gate, 14 software tests); no payout access, mining authorization or new session. Four retained verified V4 proofs identify combined LDE/leaf work at 18.317–18.752 s. Five offline no-device discriminator tests passed; actual mount isolation and embedded CUDA still held. No new mining throughput or physical accelerator qualification. [Evidence and limits](benchmarks.md#december-12-utc--r6-carrier-diagnosis-and-public-intake-control).

## December 12 UTC — R6 CPU ABI and NOID mapped density

R6 exact frozen CPU worker ABI PASS (10.376 s, stock validate-only fixture accepted, wrong digest exit 2, overall exit 0 and independent release). No search/proof. Five isolated internal system-manager patch tests passed; successor package, carrier, clean-user install, installed GPU quick/uninstall and signing remain separate. Frozen release retained.

NOID FK33-targeted matched generic mapping completed after a prior 120 s timeout. Resident and banked stock simulation parity at 273 clocks/nonce; baseline/candidate mapped counts 26,297/40,383/27,149 logic LUTs respectively. Banked FFs 4,534→1,605, 30 RAMB18E2 inferred, but modeled density falls 3.14%; resident falls 34.88%. Both rejected, baseline retained; no fitted timing, Vivado escalation or physical FK33 qualification.

V4 no-device mask discriminator reproduced 226 and released; successor held. Stock CPU LDE oracle 112 digests across seven widths, CUDA source uncompiled. Native PRL kit offline PASS; operator target/enrollment pending. Zecnero final ACK log drain 16 tests passed, no new live run. No new distributed, Windows or AMD hardware result. [Evidence and limits](benchmarks.md#december-12-utc--r6-cpu-abi-and-noid-mapped-density).

## December 12 UTC — Zecnero live canary and sustained guard stop

Corrected two-thread Zecnero live canary PASS (43.663 s full unit, 830.9 H/s 10-second sample, 1 protocol ACK / 0 rejects, independently corroborated worker activity). Subsequent 600 s intended sustained run stopped after 119.351 s, host direct-reclaim guard +575 pages, exit 1/release PASS; 7 observed ACKs / 0 rejects, 979.0 H/s final 10-second sample. Partial counts, no payout, no sustained pass or continuous deployment. Original guards and no automatic restart retained. R6 successor pair refused before either build arm on occupied shared locks; fresh pair still required. CUDA no-device census confirmed nested host-backed mount, no integrated GPU qualification. NOID simulation and Zecnero trace/model feasibility reject escalation; no physical FPGA claim. [Evidence and limits](benchmarks.md#december-12-utc--zecnero-live-canary-and-sustained-guard-stop).

## December 13 UTC — cooperative PRL audit and R6 successor

Four retained physical matched pairs independently audited, 102 pinned inputs verified locally; equal 1,310,720 candidates and 160 stock proofs per mode. +9.58% useful-window throughput, GPU board energy 640.434→575.192 J; full custody/recovery/evidence wall 52.484→416.910 s. No sustained or whole-system gain, no new physical run; warm-residency and recovery qualification remain open.

Unsigned R6 successor pair PASS (five outputs matched, release confirmed), 24 pinned dependencies and offline loader, 17 focused tests, exact successor CPU ABI positive/wrong-digest controls exit 0/released. Build-free import/uninstall fixture PASS, actual managed no-device install/uninstall and installed GPU quick/uninstall pending. No release signing. V4 no-device OCI positive SIGABRT, PID 0/empty manager cgroup, negative not started; diagnosis pending. Three offline LDE/FRI layout tests PASS, 128 openings and 22,912 field evaluations, no integrated GPU execution. No new live pool, Windows, AMD or distributed qualification. [Evidence and limits](benchmarks.md#december-13-utc--cooperative-prl-audit-and-r6-successor).

## December 13 UTC — R6 managed installation and offline accelerator controls

Exact unsigned R6 successor actual no-device managed import/stock preflight/help/uninstall **PASS**, 22.135 s, exit 0, independently sealed and released. Prior lock refusal, typed empty device-array mismatch and read-only pip temp failure resolved without widening policy; failed scopes released. Separate installed RTX 3080 attempt stopped at CHECK (Rust/Cargo 1.98.0 not visible in disposable HOME), no quick/proof; cleanup confirmed. Scoped fix six tests PASS; actual GPU quick/stock proof/uninstall still held pending local authentication of already approved run. Signing and existing beta unchanged.

V4 no-device OCI abort included pthread_create EAGAIN; residual runtime entry remains, exact cause not established. Linked CPU stock LDE parity and host/Rust ABI tests passed, async ownership four cases; no CUDA execution or full-proof acceleration. Cooperative PRL epoch replay 11/11, combined warm controls 21/21, compact five-pair replay confirms serial FPGA cost exceeds matched native AVX2; fitted warm PCIe path and real sustained comparison held. RandomX crossover compile-only PASS, no benchmark. No new live acceptance, AMD, Windows or distributed qualification. [Evidence and limits](benchmarks.md#december-13-utc--r6-managed-installation-and-offline-accelerator-controls).

## December 13 UTC — R6 installed RTX 3080 qualification

Exact unsigned R6 successor (archive SHA-256 `f5345b3a9ea1a4ccafea2534581aac4471bfc58bfe494b79ee81e64db285a1a8`): corrected actual managed installed one-RTX-3080 offline quick/proof/uninstall **PASS**. Exit 0, 129.121 s full invocation, 200 search attempts in 0.715 s, fresh wrapped proof independently accepted and corrupted control refused. Managed uninstall, empty final GPU roster, cgroup absent and five free locks confirmed; existing 340 W cap retained. No live pool work. This closes the prior installed CHECK blocker for the exact tested scope, not every GPU/OS or a mining-speed qualification. Local reviewer `READY_FOR_SEPARATE_RELEASE_REVIEW`, nine package tests PASS. Technical/source-rights decisions, guide acceptance, signing authorization, signed-install verification and separate publication approval still pending. No new signed release. [Evidence and limits](benchmarks.md#december-13-utc--r6-installed-rtx-3080-qualification).

## December 13 UTC — RandomX host crossover and fused CUDA compile

Stock-digest-checked two-core RandomX scheduling crossover **PASS** (six 10 s arms, 84.442 s full, 37 guards and release PASS). Measured CPU displacement 0.83–1.01% for two simulated cards, 1.39–2.67% for one; deadline losses, shared-core concentration and 1.69% baseline drift retained. Combined rates are modeled, no physical FPGA result. Separate paced actual-compiler ABBA paired mode delivered 26 more timely slots but cost 5.49% more CPU per timely slot; keep serial. Exact FP arithmetic, scratchpad/HBM, fitted transport and system-power feasibility remain open; no programming or build escalation implied.

V4 fused SM86 compile-only PASS (three cubins, two kernel symbols, linkage, release); zero GPU execution. PID-controller fork refusal identified in previous OCI run, exact enforcing limit/residual unresolved. PRL signed intake 36/36 offline, real operator enrollment/issued target pending. R6 maintainer decisions and signing lineage staged, separate signing/publication not authorized. No new live acceptance or physical Windows/AMD/distributed result. [Evidence and limits](benchmarks.md#december-13-utc--randomx-host-crossover-and-fused-cuda-compile).

## December 13 UTC — RandomX arithmetic and finite-memory gate

RandomX v2 packed arithmetic host reference and matched serial/ring RTL simulation PASS (688 vectors per arm; II 55/11). Initial Yosys frontend failure preserved, corrected generic mapping PASS with 2,280/7,249 LUT and 795/2,833 FF; ideal equal-clock issue/LUT 1.57×. Exact radix-4 slice PASS 688 vectors, transfer 56→28 clocks, II 11→10; no mapped radix-4 resources or routed frequency. Finite 21-context HBM replay retains 1,536 stock samples and 590,306 ordered retirements but charged model peaks at 145.71 H/s in the 60-clock controls and best uncharged 147.70 misses 160.08. Full-card escalation held until exact dependent reply-latency improvement; no physical FPGA gain.

V4 same-context split/fused SM86 comparator compile-only PASS; exact ELF/receipt-bound scorer three focused controls PASS, no device execution. Existing authenticated OCI residual diagnostic, isolation and device admission gates remain. R6 technical/rights/guide decisions and native PRL operator target/enrollment unchanged. No new live pool, Windows, AMD or distributed qualification. [Evidence and limits](benchmarks.md#december-13-utc--randomx-arithmetic-and-finite-memory-gate).

## December 13 UTC — RandomX mapped resource gate and CUDA isolation

RandomX causal current-dataset replay PASS (590,306 ordered retirements, identical matched traffic; charged model 145.708→147.981 H/s at assumed 60 clocks, 112.495→115.107 at 120). Tail cache census no-go (10/5,898). Matched radix-4 xcup map PASS (688 vectors; 6,346 LUT/1,813 FF vs 7,249/2,833, II 10 vs 11; ideal equal-clock issue/LUT +25.65%, routed timing unknown). Ordered AXI3 slice and eight-logical-channel integration offline PASS; 17 fixture retirements, synthetic peer. Octant-only map PASS: 22,427 LUT/17,079 FF/88 RAM32M16; three arithmetic rings plus octant partial subtotal 41,465 LUT/22,518 FF. Eight physical 256 MiB apertures short by 72,089,536 bytes before other state; hot-bank inference FAIL before primitive techmap (19 internal wrappers vs 21 asserted; neither is a mapped count). Full engine fit/clock/CDC, physical memory, accepted work and system power remain unqualified. Conditional 10%-added-power energy parity requires 140.69 H/s/card for one or 86.10 for two, not physical rates.

V4 attended read-only OCI diagnostic PASS; stable empty residual confirmed; four offline release-fence tests PASS. Cleanup not performed in reviewed evidence. New shift/mask ELF static acceptance FAIL, held; earlier paired ELF preserved. No integrated GPU run, isolation/device admission pending. R6 maintainer decisions and PRL operator enrollment remain separate; no new Windows, AMD, distributed or live qualification. [Evidence and limits](benchmarks.md#december-13-utc--randomx-mapped-resource-gate-and-cuda-isolation).

## December 13 UTC — RandomX vendor bank and stock VM context

RandomX corrected single-bank vendor simulation **PASS**, 19 URAM288, 102,144 write-enable / 1,995 read-idle checks, 21 pages / 42 boundary rows / 168 masked updates and held output. Earlier masked-write failure and two frontend failures retained; corrected wrapper exit 127 due to missing final log-check utility, independently replayed sealed predicates PASS and released. Eight-bank 152 URAM budget is a projection. One mapped lane plus seven behavioral context lanes compiled but watchdog stopped at full I/O PSI 0→6.34; no vendor verdict or pressure attribution.

Stock-derived five-instruction and dual-context RTL integer states match native, ordered issue and cancel/drain PASS (seven stock retirements in two-context fixture). Actual packed stock FDIV_M/FSQRT_R and RTL FDIV operand formation through behavioral context match; two executed CFROUND transitions drive exact packed FSQRT. Original canceled internal token refused by context; explicit epoch/cancel derivative suppresses it, 688-vector regression PASS, simulated 28 clocks / II 10, new mapping absent. Packed add/sub 1,060 SSE2 pairs / 2,120 words across four rounding modes PASS, three clocks / II 1 in simulation; mapping and integrated load path pending. No fitted memory aperture, whole-VM parity, full-card fit, actual FPGA throughput or power.

V4 exact empty OCI residual cleanup and independent absence check **PASS**; new no-device diagnostic staged, not run in reviewed evidence. Full isolation and separate physical CUDA admission remain. No R6 release, PRL enrollment, Windows, AMD, distributed-host or live qualification change. [Evidence and limits](benchmarks.md#december-13-utc--randomx-vendor-bank-and-stock-vm-context).

## December 13 UTC — RandomX resident contexts and owner-local reads

Packed FP add/sub generic size map exited 0 and released but **FAIL area screen** (4,136 versus 3,173 logic LUT); reduction required. Memory-word conversion and packed multiply matched stock (520 + 304 conversion checks, 784 multiply pairs / 1,568 words), shared queue 21 exact ordered retirements and two cancellations. Stock FP architectural writeback, CFROUND/FSQRT, MUL/FSQRT arbitration and FDIV_M load-to-writeback all passed bounded fixtures; multiply/shared resources and complete VM integration remain unqualified.

Stock decoded CBRANCH and autonomous resident branch/integer-memory fetch **PASS**, including cancellation and already-accepted STORE side effect retained. Two independent resident stock contexts: 24 exact GPR retirements, six terminals, two drops, zero stale publication; initial checker census failure retained. Matched owner-local read A/B **PASS**: younger reply retirement 9→3 clocks live older read, 21→3 canceled older read; both arms 24 exact banks and barrier controls pass, nine added logical metadata bits, no payload added. First barrier checker refusal retained. Matched response/control cone frontend **PASS** with identical 52 ports and memory cuts; size-only run staged, not executed. Full-card mapping, physical memory and fitted timing, actual rate and power remain open.

No new native PRL enrollment, physical CUDA, R6 release, Windows, AMD or distributed-host results. [Evidence and limits](benchmarks.md#december-13-utc--randomx-resident-contexts-and-owner-local-reads).

## December 13 UTC — RandomX resident admission and stock instruction prefix

Two-owner matched generic response/control size map **PASS** (3,706→3,218 logic LUT, 1,298→1,281 FF, MUXF increases 1,057→1,217, identical memory leaves). Four logical owners, 262,144 beat origins, 17 publications, five early, canceled oldest drains while peers publish **PASS**. Drain-gated replacement, sealed program and diagnostic frame admission **PASS**; nine stock banks, seven invalid frame offers stage none; initial timing checker refusal retained. Native diagnostic encoder matches captured bytes and 16 refusal controls; 256 samples/arm per block, local file-path median 10.2925→5.330 µs, equal-ready encode/copy 99→87 ns. Not physical transport performance.

Detached dataset-ticket drain **PASS**, zero detached publications; native stock first-iteration oracle captures all 384 dynamic PC steps, 99 events, exact 64-byte dataset item and seven refusal controls. Resident RTL separately extends through PC13 with latest 50 full-bank matches, nine persistent accepted stores, 120 positive simulation clocks to explicit PC14 stop, 421 full fixture clocks; held/in-flight cancel and failed load pass. First testbench compile refusal retained. Full resident iteration, DATASET, four-owner mapping, complete resource fit, actual clock and power remain unqualified. No-device CUDA diagnostic receipt expired without execution; fresh attended receipt and separate admission still required. No new physical Windows, AMD, PRL, distributed or release qualification. [Evidence and limits](benchmarks.md#december-13-utc--randomx-resident-admission-and-stock-instruction-prefix).

## December 13 UTC — RandomX resident stock bytecode image

One complete captured stock RandomX v2 program-0 decoded bytecode image retired in resident CPU-host RTL simulation: **384 instructions in 2,487 simulation clocks**. Four directed cases matched 1,104 full architectural banks and 78 accepted STORE effects in 7,688 total simulation clocks. Nine-bit PC crossed 255→256 and held at image-end PC384 without extra issue or wrap. Behavioral cold reads and masked AW-before-W write with stable data/strobes and matching B passed; error/cancel controls suppressed unpublished state. This is one bytecode image, not a full RandomX iteration, hash, mining rate or hardware result.

No DATASET join, scratchpad epilogue, repeated iteration, full hash, full-card mapping, fitted timing, physical HBM or FK33 device run established. CPU model/OS, wall time, mining warm-up/scored interval, watts, temperature, proof/share outcomes not reported or inapplicable. No new physical PRL, FP8, Windows, AMD or distributed-host qualification; historical graphic and signed releases unchanged. [Evidence and limits](benchmarks.md#december-13-utc--randomx-resident-stock-bytecode-image).

## December 13 UTC — RandomX three resident iterations and CUDA diagnostic

Three sequential initialized stock RandomX v2 program-0 iterations now pass through bytecode, selected stock light-dataset XOR, AES and both acknowledged scratchpad exit writes in CPU-host RTL with modeled memory. The third-exit fixture matched 1,152 dynamic PC/full-bank checks and 297 scratch events across three directed arms; one positive exit, AXI error and cancel/drain negatives. Each positive image retires 384 instructions. No fourth prologue, full hash, autonomous full-program loop, mapping, routed timing or physical FPGA rate. Native witnesses and modeled memory are retained; one 64-clock first-beat demand/EARLY comparison saves 67 of 2,558 simulated clocks. Explicit immediate ordinal, owner/epoch, replay and drain controls passed; matching error/cancel cases suppress publication and preserve accepted write effects. Original fixture failures retained. Full program loop, hash, mapped resources/timing, physical memory and watts remain unqualified.

The attended no-device CUDA isolation diagnostic actually ran but exited 1 after 8.010 s: the pre-GO argument-vector check refused; no counters, probe stdout or isolation verdict were captured. Exact refused argv was not retained, so cause is unresolved. Subsequent independent readback confirmed release. Offline correction is in preparation; no rerun or physical CUDA admission. No new R6 release, native PRL enrollment, Windows, AMD, distributed-host or live qualification. [Evidence and limits](benchmarks.md#december-13-utc--randomx-three-resident-iterations-and-cuda-diagnostic).

## December 13 UTC — RandomX digest-loaded jobs and scratch initialization

**OFFLINE PASS:** bounded autonomous three-iteration session (one OPEN; 3,456 stock bank matches); digest-bound variable-image intake, stock CFROUND, second distinct stock iteration exit, sequential explicitly reseeded replacement and in-flight cancel/drain controls. Two stock AES 1 KiB prefixes and the tagged hot/cold boundary window pass. **OPEN:** full 2 MiB scratch fill, general iteration and program chain, full hash parity, full-device map/fit, physical HBM/CDC/timing, legitimate device build and separately admitted FK33 canary. ZMR first-hash/live-canary priority is roadmap, not hardware qualification.

**CUDA BLOCKED:** compact SM86 candidate parked after static rejection; R2 no-device diagnostic refused before GO on missing PID controller file, independent release confirmed. Seven offline coverage checks passed, no fresh device admission. Original comparator retained. No new mining, Windows, AMD, distributed proof, or release qualification. [Evidence and limits](benchmarks.md#december-13-utc--randomx-digest-loaded-jobs-and-scratch-initialization).

## December 13 UTC — RandomX full scratch and shared AES ingress

**OFFLINE PASS:** authentic full 2 MiB scratch initialization (65,536 exact writes/ACKs), live derived prologue and first stock iteration (384 banks, 99 operations, 24 stores, four exit ACKs) with modeled HBM. Previous zero-seed boundary oracle provenance corrected. Shared-round ingress matched generic map passes after cast refusal and bounded OOM: LUTs 23,072→11,608, FF 13,611→5,950; no scratch arrays, HBM or VM included. Full shared-round stock replay passes; original timing scorer refusal retained and additive timing-origin correction confirms identical absolute finish, not a speedup. Native CPU stock oracle 12/12 official full hashes, eight diagnostic frames lowered, terminal CPU scratch and final digest match; separate 1 KiB RTL finalizer passes.

**OPEN:** general autonomous full iteration/program chain, full-length RTL finalizer, full FPGA hash, resident VM and complete device mapping, fitted timing and physical memory, actual hashrate/watts and separately admitted ZMR live canary. No new physical CUDA, PRL, Windows, AMD, distributed proof or release qualification. [Evidence and limits](benchmarks.md#december-13-utc--randomx-full-scratch-and-shared-aes-ingress).

## December 13 UTC — RandomX stock finalizer and dataset provisioning

**OFFLINE PASS:** Full-length HashAes1Rx4 RTL finalization now matches all 32,768 sequential 64-byte beats from authentic CPU-produced terminal scratch, yielding the exact 64-byte stock result at 163,863 simulated clocks; combining it with the CPU register prefix reproduces the official digest. All seven stock inter-program BLAKE2b-512 seeds match (196 simulated clocks each). A native CPU 2,048-iteration predecessor supplies the authentic carry-in to a bounded RTL successor entry (12,917 clocks, two reads, zero writes); no successor bytecode ran. Generic separate component maps give a partial one-copy budget of 65,166 LUTs, 30,786 FFs and 66 DSP48E2s, not whole-card fit. Logical nine-window dataset placement and bounded durable provisioning/custody pass; raw AXI3 ID reuse remains blocked (64 unique IDs exhausted versus 68,157,438 writes required). Full resident program execution, physical HBM, routed timing, complete FPGA hash, live mining and watts remain unqualified.

**OPEN:** full-length resident execution, full stock dataset transfer and verified endpoint ID reuse, physical storage/shell mapping, routed timing, ES1-compatible admitted build and one-card live canary. Prior failed maps, strict trace/scorer failures, compile failure and native cache refusal remain documented. No new CUDA, PRL, Windows, AMD, distributed proof or release qualification. [Evidence and limits](benchmarks.md#december-13-utc--randomx-stock-finalizer-and-dataset-provisioning).


## December 13 UTC — RandomX resident overlap and shared arithmetic

**OFFLINE PASS:** One admitted native-backed program-1 session completes two stock iterations autonomously (768 retirements, 164 scratch ACKs, 38 bytecode stores, eight epilogue ACKs; 4,973 simulated OPEN-to-terminal clocks). With two authentic program-0 contexts and a shared finite memory peer, overlap reduces modeled clocks 6,102→3,302 at 60-cycle service and 7,122→4,022 at 120 cycles (45.89% and 43.53% lower latency). Shared packed add/sub maps 8,272→4,581 LUTs (44.62%) with identical 3,302-cycle retained trace; shared packed multiply maps 2,830→1,863 LUTs and 48→24 DSPs with 60 added simulated clocks. Two 19-URAM banks pass vendor-model integration; high-aperture AXI00 readback and ordered return pass modeled fixtures. These are CPU-host RTL/xcup component results, not physical FK33 speed or whole-card fit. Full resident program/hash, full dataset transfer and safe nine-window ID reuse, physical CDC/HBM/timing, power and live mining remain open.

**RETAINED LIMITS:** first aperture row failure, add/subtract independent fixture incorrect census (exit 1; final probe unreached), two-bank compiler cap refusal (exit 153), and dual narrow bank issue no retirement gain. Corrected fixtures passed as scoped; common integer product map pending. Historical serialized low-block BID reuse does not establish safe high-aperture/full-dataset reset and late-response handling. Disabled fit top is source-only; actual routing, qualified command/image/custody and full hash still required. No new physical GPU, AMD, Windows, distributed proving, PRL or release qualification. [Evidence and limits](benchmarks.md#december-13-utc--randomx-resident-overlap-and-shared-arithmetic).


## December 13 UTC — RandomX eight-bank context and shared keyed AES

**OFFLINE PASS:** All eight vendor-model hot scratch banks now pass at the actual ordered context boundary: 21 logical owners, 16 masked writes, 149 retirements, two cancellations, 152 logical URAM288 instances. Matched keyed AES sharing maps 14,844→9,658 LUTs (34.94% less) and 2,102→1,076 FFs (48.81% less), but pair latency rises 33→50 simulated clocks (+51.52%). Measured disjoint two-context inventory including steering and ordered payload is 155,198 LUTs with original integer paths or 158,934 with common products; one separately mapped image-intake path adds a distinct 4,123-LUT scope, not a simultaneous two-owner qualification. Common integer product control mapping trades 42→16 DSPs for 1,868 additional LUTs per VM. Stock high-tail epilogue and drain controls pass on the modeled shared AXI00 endpoint. These are CPU-host RTL and generic xcup component results, not a fitted card or measured mining performance.

**RETAINED LIMITS:** initial shared-endpoint cancellation response failure and BLAKE2b preflight pressure refusal; corrected invocations passed within unchanged scope, release confirmed. Full stock program/hash, complete physical dataset transfer and safe ID reuse, fitted HBM/CDC, routed timing, actual watts/rate and live single-card ZMR canary remain open. No new physical CUDA, Windows, AMD, PRL, distributed proof or CPU mining qualification.

**RELEASE VERIFICATION HOLD:** The published sequence-2 signed beta verification index expired on December 13, 2026 at 11:23:57 UTC. The original assets and historical qualification remain unchanged; continued current release verification requires a separately authorized renewed signed index. Expiry alone does not establish installed software shutdown. The exact unsigned R6 successor remains technically tested only in its documented one-RTX-3080 Ubuntu 24.04 offline scope; technical/guide and separate source-rights decisions are still pending. R6 has no assigned index or sequence. Signing and publication are separate decisions. CUDA/OCI follow-up parked, no new physical GPU acceleration. [Evidence and limits](benchmarks.md#december-13-utc--randomx-eight-bank-context-and-shared-keyed-aes).


## December 13 UTC — RandomX continuous vendor-bank execution and paired exits

**OFFLINE PASS:** eight vendor hot banks with modeled cold backing; one authenticated image/OPEN, two continuous stock iterations, 768 exact retirements and eight exit ACKs without host reseed. Two contested logical contexts also pass continuous bytecode-to-epilogue join on persistent memory, 768 retirements at 3,302 simulated clocks plus reported 347-clock exit stage, both exact stock banks and eight typed ACKs. Next paired continuation witnesses verified by native CPU reference; RTL continuation not yet passed.

**RETAINED LIMITS:** two 20 s simulator cap stops (exit 124), second-iteration wrong stimulus (exit 1), paired exit duplicate declaration and VPI parser refusals (exit 1 each); corrected scoped fixtures pass. Complete autonomous stock program and full hash, full dataset provisioning and safe ID reuse, physical HBM/CDC, fit/routed timing, compatible ES1 build and separately admitted single-card live canary remain open. No actual card rate, watts, shares or new GPU/CPU mining, AMD, Windows, PRL, distributed proof or release qualification. [Evidence and limits](benchmarks.md#december-13-utc--randomx-continuous-vendor-bank-execution-and-paired-exits).


## December 13–14 UTC — RandomX paired continuous iterations and shared seed intake

**OFFLINE PASS:** Two uninterrupted resident stock contexts complete two iterations each on persistent vendor-modeled hot and modeled cold memory (1,536 exact retirements, 16 exit ACKs, one fabric OPEN, 82.05 s VVP). Shared BLAKE2b seed compression passes independent native terminal witnesses and per-owner revocation/hold/stale controls; 196 simulated clocks per compression, 25,324→14,569 mapped LUTs (42.47% less), 8,532→4,349 FFs (49.03% less). Two scoped successor intakes admit independently seeded exact stock images, 384 words each, one held launch per owner; partial canceled image has no descriptor or launch effects, peer completes.

**RETAINED LIMITS:** original hexadecimal scorer refusal, continued-phase duplicated-prefix scorer refusal and second-exit Icarus elaboration failure retained; corrected retained scoring (no HDL rerun) and scoped successor fixture passed. Full-count seed authority is supplied by the fixture, not a complete 2,048-iteration RTL program. No successor instruction fetch/execution yet. Full eight-program hash, full dataset provisioning/ID reuse, physical HBM/CDC, complete fit/routed timing and compatible admitted ES1 canary remain open. No new actual H/s, watts, shares, GPU/CPU mining, AMD, Windows, PRL, distributed proof or release qualification. [Evidence and limits](benchmarks.md#december-1314-utc--randomx-paired-continuous-iterations-and-shared-seed-intake).

## December 14 UTC — RandomX paired independent successor execution

**OFFLINE PASS:** Two independent stock program-1 successor prologues match native entry banks/modes/pointers in 45 simulated clocks. The missing native successor bytecode witness passes 384 retirements; both distinct successor streams then pass 768 exact retirements through shared vendor-modeled hot context and finite cold backing in 2,832 simulated clocks, stopping at PC384 with zero dataset claims.

**RETAINED LIMITS:** Original prologue scoring envelope exit 1 for missing pointer fields; additive metadata-bound custody passes unchanged scorer and one-bit wrong-pointer negative without replay. These separately staged entry/bytecode fixtures do not establish full autonomous predecessor/successor custody. Successor dataset and exit, complete 2,048-iteration RTL program, full eight-program hash, physical HBM/CDC, whole-card fit, routed timing and admitted compatible ES1 canary remain open. No physical mining rate, watts, shares or new GPU/CPU mining, Windows, AMD, PRL or distributed proof qualification. [Evidence and limits](benchmarks.md#december-14-utc--randomx-paired-independent-successor-execution).

## December 14 UTC — RandomX host verifier and compiler

**OFFLINE PASS:** 12 official CPU digests reconciled, wrong-but-valid substituted digest and incomplete/stale inputs refused, EOF gating, timeout/reap and dual producer/verifier terminal fixture pass. Matched flat dependency compiler preserves 408 ordered comparisons and reduces median CPU/program 16.70%; paced 2,048/2,048 timely per arm, CPU per timely program down 8.40%. Python cold parser passes 787-case differential but complete one-shot CLI is slower, so original remains preferred.

**RETAINED LIMITS:** first cold compiler launcher exit 134 (stdin lost); corrected run passed. Cache cold regression and full CLI regression preserved. Candidate attended crossover staged only; no production caller integration, full stock RTL hash or physical acceleration. Successor-exit scope paused pending review. Exact licensed build, fitted timing/CDC, physical HBM/readback and compatible canary remain gated. R6 decisions and signed verification renewal remain separate. [Evidence and limits](benchmarks.md#december-14-utc--randomx-host-verifier-and-compiler).


## December 19 UTC — RandomX/ZMR routed digest leaf diagnostic

**ROUTED DIAGNOSTIC ONLY — NOT QUALIFIED:** Production-target digest leaf build `d3dd18b7` completed place and route in Vivado 2026.1. At matched 5.000 ns constraint, LUTs 4,744→4,477 (−5.63%), FFs 6,434→6,429; WNS +0.576→+0.402 ns, hold +0.020 ns and pulse +2.225 ns unchanged, zero failing endpoints. Independent handoff reports 17 archived verified reports and release verification. Intentional epoch-census refusal returned native and manager exit 1; mapped history-cell per-cell connectivity and timing were not verified. Source-only census started, not completed. No change to full-card, ES1, physical HBM, full hash, or live-mining qualification. [Evidence and limits](benchmarks.md#december-19-utc--randomxzmr-routed-digest-leaf-diagnostic).

## December 19 UTC — Quantus offline telemetry collector qualification

**OFFLINE PASS:** Imported RushMiner snapshot reporter passed 12 tests and both saved examples; follow-up saved-data adapter passed six tests and reproduced historical single-FK33 vendor telemetry (100.7 MH/s, 203 accepts, 3 rejects). No new physical run, independently credited pool result or qualified live collector. The raw numeric projection does not establish hardware error count, power or temperature. Actual invocation-bound telemetry export, fitted-revision compatible image and vendor-license boundaries remain prerequisites. [Evidence and limits](benchmarks.md#december-19-utc--quantus-offline-telemetry-collector-qualification).

## December 21 UTC — FK33 XDMA output-product diagnostic

**Console-observed offline stage complete; artifact review pending.** Vivado 2026.1 reported XDMA output-target generation, native/service exit 0, 60.706 s managed wall time. Parent synthesis was held; no bitstream, timing or physical qualification. Independent review of generated outputs, per-IP license reports, source/constraints and release remains required. [Evidence and limits](benchmarks.md#december-21-utc--fk33-xdma-output-product-diagnostic).

## December 22 UTC — FK33 Pearl FP8 diagnostic synthesis

**DIAGNOSTIC SYNTHESIS PASS — NOT PHYSICAL QUALIFICATION:** Build `70d9563d` exited 0 after 369.020 s guarded time; independent terminal, release and checkpoint review closed. Pre-route WNS −0.644 ns and WHS −0.634 ns; diagnostic application disabled. Reviewed implementation mapping and separate signed admission remain required. No routed timing, bitstream, physical run or measured 5% GPU+FPGA gain. Offline baseline-preparation controls passed; live single-GPU baseline remains held on enrolled observers and a fresh one-use receipt. [Evidence and limits](benchmarks.md#december-22-utc--fk33-pearl-fp8-diagnostic-synthesis).
