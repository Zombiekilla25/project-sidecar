# Hardware coverage, December 6, 2026

The Linux, Windows and FPGA inventories below count physical devices separately from benchmark results. Results with different algorithms or memory sizes have separate entries in the [measurement ledger](README.md). The owner confirmed that the newer Windows computer has an **RTX 5060**. The previously mentioned RTX 5080 is **not owned** and has been removed from the test queue.

| Platform | Observed devices | Measurement or remaining condition |
|---|---|---|
| Ubuntu 24.04, Core i9-9900K | Two RTX 3080 10 GiB | The compute card has scored 30-minute intervals for private Testnet2 FP8 and for current-mainnet PearlHash at 220 W. The other card drives the desktop. |
| Ubuntu 22.04, Pentium G4400 | Two RTX 3070 8 GiB | One card completed a 660 s private Testnet2 exposure with 22 peer acceptances. On current PRL the 3.9.3 miner completed a 30-minute scored window with 66.75 TH/s over 98.36% rate coverage, 13 backend acceptances, 80.17 W mean board draw and a 52 °C peak at the existing 220 W cap. The earlier 3.9.0 partial remains in the ledger. |
| Same seven-card rig | One RTX 3060 12 GiB and one RTX 3060 8 GiB | The 12 GiB card completed a 30-minute current-PRL interval at its existing 170 W cap with SRBMiner 3.9.3. It reported 55.23 TH/s over 96.70% of the window, 156.25 W mean board draw, 72 °C peak and seven backend acceptances. The earlier 3.9.0 partial result and the one-share private Testnet2 canary have separate ledger entries. Both RTX 3060 native single-job trials returned a fresh opening and retired locally during proof. The 8 GiB card completed a separate 30-minute current-PRL run with SRBMiner 3.9.3 at its existing 170 W cap: 54.44 TH/s over 98.92% of the window, 145.84 W average board draw, 61 °C peak and nine backend acceptances. Independent pool rate and counts were unavailable. |
| Same seven-card rig | Two RTX 3060 Ti 8 GiB | One card has an outstanding historical PCIe/Xid fault. The healthy card also produced a peer-credited private Testnet2 share in a 49.908 s canary. It completed 30 minutes on current PRL at its existing 200 W limit. SRBMiner 3.9.3 averaged 72.52 TH/s, with 20 backend acceptances, 183.69 W average board draw and a 70 °C peak. The pool did not return a worker rate or share counters. |
| Same seven-card rig | One RTX 3080 10 GiB | The Ubuntu 24.04 desktop result does not qualify this Jammy board. |
| Ubuntu 26.04.1, Pentium G4400T | Eight AMD Navi 23 devices, including the selected ASUS RX 6600 XT | Two current samples found no miner or device-file owners. The selected board passed the installed OpenCL loader and cold admission checks. A CPU-only addressing differential matched 66,205/66,205 cases (7,688 new-branch cases); no GPU device calls. Target compilation and loaded electrical envelope remain open. Other boards retain their individual subsystem identities in the private inventory. |
| Native Windows, Core i5-14400F | One RTX 5060 8 GiB | CUDA 13.5 and MSVC tools identified. PowerShell parsed five staged scripts. [Compile-only launcher](https://github.com/Zombiekilla25/project-sidecar/issues/11#issuecomment-7460915809) passed 25/25 portable tests; native compile and GPU execution remain untested, pending advancing CPU-package telemetry and fresh admission. The native host has already run verified x64 CPython 3.12.10 and checked an empty bounded Windows Job Object ([host milestone](https://github.com/Zombiekilla25/project-sidecar/issues/11#issuecomment-7461776632)). |
| Native Windows, 20 logical CPUs | One RTX 3060 12 GiB | The native CUDA/MSVC/Rust/Python development environment was unavailable in the enrolled session. |
| Ubuntu 26.04, Core i7-7700K | CPU proof worker | A real off-host proof stopped at the 75 °C guard. See the measured peak and incomplete proof in the ledger. |
| Ubuntu 22.04, Intel N100 | CPU verifier | The user manager delegates memory and task controls. A one-logical-CPU verifier with affinity changes denied reached the host swap-out stop. |
| Commissioned FK33 hosts | Six cards on one host, two on the other | One active vendor worker owned all six card descriptors. On the other host both cards were present and no matching vendor worker was visible. No per-card rate, shares, watts or temperatures could be verified from the available output. |

The matched FK33 accelerator route passed at a 6.667 ns clock constraint. It is a tool result; it supplies no physical throughput measurement. A separate [current-mainnet V3 host/RTL canary](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7461059000) matched 66 digest/target comparisons and replayed 20 transcripts offline; native ES1 image, restore and mailbox remain open. Details are in [issue #4](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7459466034).

## December 8 follow-up — physical FK33 diagnostic

The December 6 inventory above remains a historical snapshot, not current fleet telemetry. One physically tested SQRL FK33 now has the following public functional measurement; no new observation of the remaining seven cards is claimed.

| Hardware/count | Backend and algorithm | Outcome and timing | Work and receipts | Power / temperature | Limits |
|---|---|---|---|---|---|
| SQRL FK33 × 1; host OS not disclosed | Native current-PRL host-prepared digest/target diagnostic; exact build identity retained privately | Functional PASS; separate eight-ticket batch wall 1.342 s, 5.961 diagnostic tickets/s; active time, warm-up and full transaction wall not disclosed | 9/9 stock digests across two experiments; eight-ticket target decisions 5 synthetic hits / 3 misses; zero external submissions; no pool or proof qualification | Board/system watts not measured in public summary; sampled 34.7 °C and 0.812 V | Return programming succeeded; final independent return-image identity check outstanding; sustained mining, supported revision and fleet qualification remain open |

[Public evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7530065261) · [Benchmark details](../benchmarks.md#december-8-utc--first-physical-fk33-current-prl-diagnostic). This supplemental coverage row does not modify the generated source-bound measurement ledger: exact diagnostic artifact provenance is retained privately and was not disclosed in the public report. No rate is assigned to the other cards.

## December 8 follow-up — physical FK33 autonomous diagnostic search

[Owner-operated trial evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7533341309) · [Benchmark and graphic](../benchmarks.md#physical-fk33-multi-job-benchmark) · [merged PR #117](https://github.com/Zombiekilla25/project-sidecar/pull/117).

| Hardware/count | Backend and algorithm | Outcome and timing | Work and receipts | Power / temperature | Limits |
|---|---|---|---|---|---|
| SQRL FK33 × 1; host OS not disclosed | Native current-PRL autonomous diagnostic search, fixed job; exact image/source not publicly disclosed | Functional PASS; core 20.892 ms, warm useful workload 301.014 ms (3,402 candidates/s), cold session 460.146 ms (2,225 candidates/s), full owner operation 115.259 s | 1,024 candidates, 2/2 expected full winner digests matched stock; 0 pool submissions/accepts | Not reported | Card restored; distinct timing windows; separate warm-up and long-duration throughput unmeasured |
| SQRL FK33 × 1; host OS not disclosed | Native current-PRL autonomous diagnostic search, two distinct fixed jobs; exact image/source not publicly disclosed | Functional PASS; core 0.668614 s (49,009 candidates/s), useful workload 1.264949 s (25,905 candidates/s), cold session 1.405624 s (23,312 candidates/s), full owner operation 115.625 s (283 candidates/s) | 32,768 candidates, 4/4 expected full winner digests matched stock; 0 pool submissions/accepts | Not reported | Owner confirmed restoration, final device identity and hardware release; separate warm-up, proof settlement, sustained mining, efficiency and fleet qualification unmeasured |

These are sequential diagnostic trials, not two additional physical cards. Different job sizes and scheduling prevent a matched-workload speedup claim. The complete owner-operation wall includes programming and recovery; neither the useful nor cold compute window includes the entire operation. Supplemental public rows retain the source-bound generated measurement ledger unchanged because exact artifact identities are not publicly available. No new status or performance is inferred for other cards.

## December 9 follow-up — physical FK33 and GPU cooperation

[Public milestone evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7554069029) · [merged PR #119](https://github.com/Zombiekilla25/project-sidecar/pull/119) · [paired measurements and graphic](../benchmarks.md#december-9-utc--physical-fk33-architecture-and-cooperative-acceleration).

| Hardware/count | Backend and algorithm | Outcome and timing | Work and receipts | Power / temperature | Limits |
|---|---|---|---|---|---|
| SQRL FK33 × 1; host OS not publicly disclosed | Native current-PRL autonomous diagnostic, second- and third-generation prototypes | Both functional PASS; 72,811.08 and 108,258.59 core candidates/s; best observed useful rates 32,836.27 and 40,055.74 candidates/s; third-generation core 0.302683 s | 32,768 candidates and four stock-verified winners per architecture qualification; six later transport/readiness stages passed, zero extra polls, recovery verified; zero pool submissions | Not reported | Core rate derived from physical cycle count and configured compute clock; useful rates include host overhead and are from transport/scheduling experiments. Exact warm-up, full owner-operation wall, source/image identity and temperatures not public. |
| RTX 3080 × 1 versus same GPU + SQRL FK33 × 1; host OS, CPU allocation and exact prototype build not publicly disclosed | Native current-PRL fixed-job diagnostic with optimized native proof service in both arms | Three matched pairs completed: 230,684.43 vs 252,253.42 candidates/s (+9.35% pooled); total job-through-verification time 2.982984 vs 2.727923 s; best pair +13.39% | 229,376 candidates and 28 independently verified stock proofs per arm; zero external submissions; 7/8 planned arms completed, final GPU-only arm not admitted; unmatched fourth cooperative arm excluded | GPU board energy 266.119 vs 219.991 J for equal paired work (−17.33%); FPGA/system energy, average board watts and temperatures not publicly reported | Separate warm-up and active-search duration not disclosed; programming/recovery excluded from paired timing; all four FPGA windows recovered and released. No sustained rate, public-pool shares, fleet or multi-GPU qualification. |
| Native CPU proof service; model, OS, count and thread allocation not disclosed in this report | Current-PRL retained-winner replay | 95.87 vs 697.38 verified proofs/s (approximately 7.27×, arithmetic means of two trials/method); full wall and warm-up not reported | Same retained winners; exact proof counts not publicly reported; zero pool submissions in campaign | Not reported | Separate replay metric, not end-to-end mining or distributed proving. |

These results do not increase the physical inventory count or establish the status of untested devices. The supplemental public table retains the generated source-bound measurement ledger unchanged because the precise build and host bindings are not publicly disclosed.

## December 10 UTC — physical PCIe-connected FK33 PRL diagnostic

[Public evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7574795105) · [Benchmark details](../benchmarks.md#december-10-utc--physical-pcie-connected-fk33-prl-diagnostic).

| Hardware/count | Backend and algorithm | Outcome and timing | Work and receipts | Power / temperature | Limits |
| --- | --- | --- | --- | --- | --- |
| FK33 × 1; host OS not publicly disclosed | Native current-PRL computation + PCIe diagnostic; exact prototype source/image not public | PASS; 66,428.53 complete-workload and 100,274.20 range candidates/s | 1,024 known-answer evaluations; zero public-pool submissions | Not reported | Exact wall, warm-up and complete owner-operation duration not reported |
| Same FK33 × 1 | Same prototype, repeated known-answer workload | PASS; 16.155 s complete workload, 63,385.08 complete-workload and 98,232.29 range candidates/s | 1,024,000 evaluations across 1,000 repeats, 6,000 commands, 2,000/2,000 expected winner responses; zero public-pool submissions | Not reported | Repeated inputs, not distinct search candidates; no separate active/warm-up or full owner-operation wall |
| Same FK33 × 1 | Same prototype, diverse resident-matrix workload | PASS; 0.3322 s complete workload, 98,637.44 complete-workload and 105,409.34 range candidates/s | 32,768 evaluations, 16 ranges, two job generations; four expected winner digests, two expected stale rejections and 16 reference cycle counts matched; zero public-pool submissions | Not reported | Physical census and winners only; all-digest check was simulation. No separate active/warm-up or full owner-operation wall. |

PCIe error counters unchanged in each scored benchmark; cleanup, original-image restoration and device release passed. No independent pool acceptance, sustained PCIe rate, multi-engine result or new fleet/device inventory implied. The prior 30-minute JTAG rate of 29,516.99 candidates/s is not a matched comparison. Supplemental coverage preserves the generated source-bound ledger because exact source and host identities remain private.

## December 10 UTC — physical dual-engine FK33 PCIe diagnostic

[Public evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7584715704) · [Benchmark details](../benchmarks.md#december-10-utc--physical-dual-engine-fk33-pcie-diagnostic).

| Hardware/count | Backend and algorithm | Outcome and timing | Work and receipts | Power / temperature | Limits |
| --- | --- | --- | --- | --- | --- |
| FK33 × 1; two concurrent engines; 140 MHz; host OS not publicly reported | Native current-PRL diagnostic over PCIe; exact prototype source/image not public | PASS; 0.184081 s complete workload, 178,009.046 complete-workload and 185,924.662 paired-range candidates/s | 32,768 evaluations (16,384 per engine), two jobs, eight concurrent-busy paired ranges, four expected winner responses matched, 26/26 commands; zero external pool submissions | Not reported | Short attended single-card experiment; no separate warm-up, active-compute wall or full owner-operation wall reported; not a mining rate. |

At actual PLL configuration, setup +0.316 ns, reported hold 0.000 ns and pulse width +0.066 ns, zero routing errors. PCIe error counters unchanged; original image restored and device cleanup passed. No permanent flash writes or fleet deployment. Reset/disconnect recovery, remaining reset CDC findings, long-duration operation, efficiency, fleet and independent public-pool qualification remain open. Two engines are not two cards; inventory count and generated source-bound ledger remain unchanged. The prior single-engine result retains its own clock, duration and scope.

## December 10 UTC — physical four-engine FK33 PCIe diagnostic

[Public milestone evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7598754877) · [Benchmark details](../benchmarks.md#december-10-utc--physical-four-engine-fk33-pcie-diagnostic) · [Merged diagnostic documentation and graphic PR #124](https://github.com/Zombiekilla25/project-sidecar/pull/124).

| Hardware/count | Backend and algorithm | Outcome and timing | Work and receipts | Power / temperature | Limits |
| --- | --- | --- | --- | --- | --- |
| FK33 × 1; four concurrent engines; 127.272727 MHz; host OS not publicly reported | Native current-PRL diagnostic over PCIe; exact prototype source/build/image not public | PASS; 0.117585 s complete workload (rounded), 278,674.805 complete-workload and 318,764.262 concurrent-round candidates/s | 32,768 evaluations (8,192 per engine), two jobs, 4/4 concurrent rounds, 32/32 expected command responses including 4/4 expected winning digests; zero external pool submissions | Board/system power and temperature not reported | Short attended fixed-work diagnostic, no separate warm-up, active-compute wall or complete owner-operation wall; physical census and retained winners only; not mining hashrate. |

Reported timing: setup/hold/pulse-width +0.316/+0.010/+0.066 ns, zero failing timing endpoints and routing errors. Scored PCIe error-counter gate, original image restoration and device release passed; all three experimental images checksum-verified after trial. No flash writes or fleet deployment. Long-duration stability, reset/disconnect recovery, remaining reset CDC findings, power/efficiency, multi-card scaling and independent public-pool acceptance remain open. Four engines do not mean four cards; physical inventory count and generated source-bound ledger remain unchanged. Earlier single- and dual-engine records retain their own scope, clocks and duration.

## December 11 UTC — physical FK33 live-job PCIe integration

[Public evidence](https://github.com/Zombiekilla25/project-sidecar/issues/4#issuecomment-7608086392) · [Benchmark details](../benchmarks.md#december-11-utc--physical-fk33-live-job-pcie-integration). One physical FK33 with the previously qualified four-engine PCIe image; these stages do not add devices to inventory.

| Hardware/count | Backend and algorithm | Outcome and timing | Work and receipts | Power / temperature | Limits |
| --- | --- | --- | --- | --- | --- |
| FK33 × 1; four-engine image; host OS and live clock not publicly reported | Native current-PRL PCIe dynamic host scheduler; exact source/build/image not public | Reference job PASS; 198,499.582 candidates/s; exact wall unreported | 16,384 candidates; both expected winners returned | Unreported | Fixed reference workload, not live acceptance |
| Same FK33 | Native current-PRL live-job PCIe canary | Physical computation PASS; overall canary incomplete; 9.236037 s measured trial, 223,514.045 candidates/s | 2,064,384 evaluations, 252 rounds; TLS authentication and current job received, zero qualifying winners; first-trial submission counters unreported; no independent pool credit established | Unreported | Coordinator requested stop; cause unresolved; cleanup, restoration and release passed |
| Same FK33 | Native current-PRL resident PCIe allocation test | Physical trial, PCIe error-counter gate and recovery PASS; duration/rate unreported | Five epochs, 7,774,208 evaluations; no reprogramming between epochs, zero genuine pool job replacements; submission disabled | Unreported | Deliberately fresh allocations, not real pool rollover or submission qualification |

Separate retained-winner verification passed for all four archived physical winners using reconstructed matching proof bytes and the original stock verifier; not new live shares. Warm-up, separate active-compute duration and full owner-operation wall are unreported. True pool-issued turnover, sustained operation, end-to-end submission/independent credit, fleet scaling and energy efficiency remain open. Supplemental public inventory only; the generated source-bound ledger remains unchanged.

## December 11 UTC — offline PRL and NOID research checkpoints

[Checkpoint details](../benchmarks.md#december-11-utc--offline-prl-and-noid-research-checkpoints). No additional physical device inventory or scored hardware measurements were established.

| Target / actual hardware | Backend and algorithm | Status and scope | Work / outcomes | Power and limits |
| --- | --- | --- | --- | --- |
| NVIDIA SM86 target; physical device count 0 in this checkpoint | Native current-PRL CUDA preparation and enrollment; exact build private | Offline correctness and compile-only PASS; device parity NOT TESTED | 32 focused enrollment tests, eight stock host parity fixtures, final kernels compiled with zero reported stack/spills; 23 offline PCIe telemetry tests | No physical rate, measured wall, power or temperature; attended retest and same-card PCIe qualification pending |
| Ubuntu 24.04 host; no device workload | Unsigned R6 proof/install adapter; exact source private | Source seal PASS; read-only admission BLOCKED | Occupied swap exceeded existing 96 MiB ceiling; no payload launched or services changed | No runtime, share or proof qualification |
| FK33 target; physical device count 0 in this checkpoint | Experimental separate NOID functional RTL; exact source private | Offline reference parity PASS; fitted implementation and hardware NOT TESTED; commercial density gate not met | 65,536 byte products, 40 reference digests, 273 simulated clocks/nonce; three simulated JTAG tests and nine-request stream fixture | No fitted clock (175 MHz constraint only), wall, power, temperature or shares; unresolved hold and compatible image remain gates |

No generated source-bound hardware ledger entry added because no hardware benchmark occurred. Existing physical results and inventories remain unchanged.

## December 11 UTC — GPU-resident PRL preparation and NOID arithmetic follow-up

[Checkpoint details](../benchmarks.md#december-11-utc--gpu-resident-prl-preparation-and-noid-arithmetic-follow-up). No new physical hardware measurements or inventory additions.

| Target / actual hardware | Backend and algorithm | Status and outcomes | Limits |
| --- | --- | --- | --- |
| NVIDIA SM86 target; 0 physical devices exercised | Native current-PRL GPU-resident A/seed launch plan | Offline four launch-plan tests, eight stock parity cases, SM86 compile-only PASS | Device parity/timing NOT TESTED; attended retest staged; no measured rate, power, wall or receipts |
| FK33 target; 0 physical devices exercised | Stock-compatible NOID GF64/S-box research | Offline 4,096 basis and 512 random products, independent digest and strict-equality checks PASS; polynomial full-field and 13 stock digests PASS; modeled 0.33% S-box density gain | Larger ragged simulations timed out; polynomial and subfield models did not improve whole-engine cost; implementation queued, hold unresolved, no fitted clock or physical rate/power/shares |

Host OS, active/full wall and warm-up unreported or not applicable. Exact proprietary source/evidence identities remain private. No generated measurement-ledger row added; previous inventory and physical benchmarks remain unchanged.

## December 11 UTC — PRL capture scoring and FPGA feasibility screening

[Checkpoint details](../benchmarks.md#december-11-utc--prl-capture-scoring-and-fpga-feasibility-screening). No additional physical hardware or scored measurements.

| Target / actual hardware | Backend and algorithm | Status and outcomes | Limits |
| --- | --- | --- | --- |
| NVIDIA SM86 target; 0 physical devices exercised | Native current-PRL CUDA capture scoring and PCIe timing diagnostics | Offline 9 CUDA tests, 8 pinned host parity cases, SM86 compile-only, 25 PCIe tests PASS | Actual device parity and timing NOT TESTED; no measured rate, power or receipts |
| FK33 target; 0 physical devices exercised | NOID split scheduling and DSP packing RTL | Offline 8 official digests, 8 stale suppressions, 32,768 tile inputs matched; stock-FK33 feasibility gate not met | Standalone implementation on hold; 2.18 MH/s model at 175 MHz before other costs; no fitted clock, physical rate, power or shares |
| FK33 target; 0 physical devices exercised | Proxima aligned-tail RTL | Offline 60 independent digests at simulated II 25, backpressure/cancellation and 120-vector layout check PASS; commercial hold | 0.613/0.744 GH/s arithmetic-only models at 175 MHz; no fitted or physical result, power or shares; no hardware lease or implementation request |

Exact proprietary revisions retained privately. Host OS, warm-up, active and full wall, measured temperature and system power unreported or not applicable. Generated measurement ledger unchanged.

## December 11 UTC — Quantus square datapath and PRL readiness

[Checkpoint details](../benchmarks.md#december-11-utc--quantus-square-datapath-and-prl-readiness). No additional physical hardware benchmarks or inventory changes.

| Target / actual hardware | Backend and algorithm | Status and outcomes | Limits |
| --- | --- | --- | --- |
| NVIDIA SM86 target; 0 physical devices exercised | Native current-PRL guarded module-packet preparation | Nine offline CUDA tests, eight pinned host parity cases and SM86 compile-only PASS | Physical parity/timing NOT TESTED; attended retest staged; no rate or receipts |
| Ubuntu 24.04 host; no device workload | Unsigned R6 R2 proof/install readiness | Three tests and both manifests PASS; read-only admission BLOCKED at 108.590 MiB swap vs 96 MiB ceiling | Ten-second read-only observation showed no swap activity or memory PSI; no install or runtime |
| FK33 target; 0 physical devices exercised | Separate Quantus Goldilocks square RTL | 4,291 reference vectors matched at ten-stage simulated latency; nine vs eleven DSP-sized product expressions | Synthesis and fitted/physical performance NOT TESTED for this square; no measured clock, rate, watts or shares; commercial hold |

Exact proprietary source identities remain private. Warm-up, scored/active/full wall, offline RTL host OS, measured temperatures and board/system power unreported or not applicable. Prior Fast66 model and historical third-party miner telemetry are separate, not new ledger measurements. Generated measurement ledger unchanged.

## December 11 UTC — guarded PRL offload and CPU readiness

[Checkpoint details](../benchmarks.md#december-11-utc--guarded-prl-offload-and-cpu-readiness). No inventory additions or scored physical measurements.

| Target / observed hardware | Backend and algorithm | Status and outcomes | Limits |
| --- | --- | --- | --- |
| Ubuntu 24.04; one observed RTX 3080, 0 device workloads | Native current-PRL SM86 guarded parity and enrollment | 17 offline CUDA and six enrollment tests; eight prior host parity cases and compile-only PASS | Physical parity/timing NOT TESTED; read-only 32 °C and configured 340 W cap, not measured draw; swap admission BLOCKED |
| One-GPU/one-FK33 modeled split; eight historical FK33 identities reconciled; 0 physical workloads | Native current-PRL PCIe descriptor, queue, split and readback intake | 13 offline controls + 128 quiet settlements; eight split controls; four prior restoration terminals matched and six file-only intake controls PASS | 19.60 ms modeled warm overhead budget, not measured speedup; same-boot identity, resident image and safe client still BLOCKED |
| Ubuntu host; no runtime device workload | Unsigned R6 and CUDA physical admission | 108.813 MiB occupied swap vs 96 MiB ceiling; guarded owner refresh prepared, prechecks passed | BLOCKED; no installation or swap change |
| CPU target; no scored CPU work | Separate RandomX, official XMRig 6.26.0 pool-free 250K benchmark configuration | Binary provenance and config dry run PASS; 58 preceding offline platform tests; user-manager scope exited 218 before workload | Attended system-manager carrier qualification pending; no CPU mining rate, active/scored wall, watts, temperature or shares |

Warm-up, full benchmark wall and measured system power unreported or not applicable. Historical proofs/recoveries are not new results. Exact proprietary source/artifact identities retained privately; generated measurement ledger unchanged.

## December 12 UTC — physical PRL enrollment retest

[Evidence and limits](../benchmarks.md#december-12-utc--physical-prl-enrollment-retest). Existing hardware only; no inventory additions.

| Hardware / backend | Status and measured outcomes | Time and energy | Limits |
| --- | --- | --- | --- |
| RTX 3080 × 1, native current-PRL fixed diagnostic | GPU-only: 28,672 candidates, 2 verified GPU proof records; 221,578.26 candidates/s through verification | READY age 28.301 ms; 6.824 J GPU board over 0.135 s | No pool submissions; full campaign wall, active/warm-up, exact OS/build/CPU and temperature not restated |
| RTX 3080 × 1 + FK33 × 1, native current-PRL USB/JTAG | Early/late joint: 28,672 GPU + 4,096 FPGA candidates each; 2 GPU proof records + 2 verified FPGA winner digests each; aggregate 140,065.42 / 138,230.21 candidates/s | GO-to-both-verified 233.948 / 237.054 ms; load-to-both-verified 3.718460 / 3.913103 s; GPU board 10.482 / 17.790 J over 0.246 / 0.241 s | Correctness and restoration PASS; end-to-end gate FAIL; no sustained rate, pool submissions, FPGA/system energy or PCIe qualification |
| CPU target; XMRig 6.26.0 RandomX pool-free 250K | Retry exited 1, clean release, exact guard unknown; diagnostic successor 59 offline tests PASS | Unit wall 13.489 s; scored/active duration and completed work unknown | No successful CPU benchmark, measured rate, watts, temperature or shares; retry pending |

Result manifest SHA-256 `9205336a5ebe432cb0f56b328ad668852fac20f265a0aabccdae399f97de8239`; private build and raw evidence retained by the worker. No modification to the generated historical measurement ledger; these three diagnostic arms are recorded in the readable ledger rather than mixing them with mining-rate rows.

## December 12 UTC — RandomX guard diagnosis and R6 preflight

[Evidence and limits](../benchmarks.md#december-12-utc--randomx-guard-diagnosis-and-r6-preflight). No additional inventoried devices or scored mining measurements.

| Hardware / backend | Status and outcomes | Time and telemetry | Limits |
| --- | --- | --- | --- |
| CPU target (model/count/OS not restated), XMRig 6.26.0 RandomX pool-free 250K | Second retry STOPPED, exit 1, inactive/PID 0/no cgroup; no valid score | Unit wall 12.856 s; subsecond trigger 18,744 direct-scan pages, 12 swap-out pages, 42.18 GiB available, full PSI 0.00, 42 °C, no OOM increment | No live cgroup attribution; no completed-work count, scored/active duration, measured watts or shares; unchanged guard |
| RTX 3080 target × 1, native current-PRL CUDA parity | Eight-case attended carrier staged; 19 offline tests/manifests PASS | No device dispatch | Physical parity NOT TESTED; no rate, power or settlement |
| Host, unsigned R6 stock-proof retry | Read-only preflight PASS at 69.531 MiB occupied swap vs 96 MiB ceiling | No runtime measurement | Runtime admission/proof/install NOT TESTED in this follow-up |
| FK33 target, PCIe intake | Same-boot topology still lacks expected XDMA endpoint; resident image/client not bound | Read-only topology only | BLOCKED; no PCIe endpoint work or physical performance |

Warm-up, scored/active and full campaign wall durations and system watts not established; exact proprietary source and raw evidence retained privately. Generated measurement ledger unchanged.

## December 12 UTC — physical CUDA parity and R6 stock proof

[Evidence and limits](../benchmarks.md#december-12-utc--physical-cuda-parity-and-r6-stock-proof). Existing hardware only; no new inventory entries.

| Hardware / backend | Status and outcomes | Time and telemetry | Limits |
| --- | --- | --- | --- |
| RTX 3080 × 1, native current-PRL CUDA preparation | Physical parity PASS: 8/8 stock cases, 40 captured file hashes; clean exit/release | Median synchronized prep 0.141 ms; diagnostic capture 2.334 ms | No matched search rate, pool settlement, measured watts or temperature |
| Unsigned R6 exact stock-proof retry (hardware allocation not restated) | Proof PASS; isolated peer accepted and rejected corrupted control; scope released | Proof phase 56.298 s | Install/customer runtime pending; no public pool credit |
| CPU target (model/count not restated), XMRig 6.26.0 RandomX pool-free light-mode 250K | TIMEOUT, no completed checksum; last 81,622/250,000; PID 0/no cgroup after release | 600.151 s timeout; last progress at 540.542 s; 926 samples; peak cgroup 284.50 MiB; peak CPU 60 °C; zero local/global memory-pressure increments as described in benchmark | Negative control only; no final hash rate or measured watts; forced-full retry staged, 65 offline tests PASS |
| FK33 PCIe intake | BLOCKED; historical fitted V1.1 trial no L0/function, restored b065; distinct prior Gen1 x1 enumeration on other card/image | Historical evidence only; no current physical action | Visual slot confirmation and exact endpoint custody needed; separate authorization for same-slot control |

Exact proprietary source/artifact and raw evidence retained privately. OS, warm-up, scored/active/full campaign wall duration and measured board/system watts not restated where applicable. Generated historical measurement ledger unchanged.

## December 12 UTC — R6 managed install and updated V4 physical witness

[Evidence and limits](../benchmarks.md#december-12-utc--r6-managed-install-and-updated-v4-physical-witness). Existing enrolled hardware; no new inventory count.

| Hardware / backend | Status and outcomes | Time and telemetry | Limits |
| --- | --- | --- | --- |
| RTX 3080 × 1 (SM86), unsigned R6 installed native FP8 fixture | Install/wizard PASS, 33,920 words matched; 200 local attempts, installed proof FAIL (no certificate); uninstall and independent release PASS | Search 0.715031 s / 279.71 fixture attempts/s, peak 33 °C, estimated 26.27 J in 0.742 s sampled coverage; proof deadline 140 s | Full installed runtime FAILED, not sustained hashrate or shares; no whole-system energy |
| CPU worker, pinned V4 Python gateway, B200 stock fixture | Fresh wrapped proof independently accepted; corruption refused; exit 0/release PASS | Prove 104.845 s, verification/refusal each 0.047 s, complete test 105.019 s; unit wall 186.581 s incl build; peak memory 7.8 GiB, zero cgroup swap | B200 semantics fixture, no B200 GPU execution or network shares |
| Same RTX 3080-origin witness, CPU V4 replay | Original local plain proof accepted; wrapped proof independently accepted; one-byte mutation refused; exit 0/release PASS | Wrap 83.463 s incl setup; verify/refuse 43.7/42.3 ms; total replay 83.624 s; 200% CPU quota | Offline one witness, different toolchain/quota than installed R6 (120%); not matched speedup or pool credit |
| CPU target, XMRig 6.26.0 RX/0 full-memory 250K, two threads | STOPPED before dataset readiness, no checksum; exit 1/release PASS | 16,576 host direct-scan pages/0.657 s; cgroup ~333 MiB, host swap 72.308 MiB, >44.28 GiB available, 42 °C | No valid rate; requested allocation not proven resident; guard unchanged |
| FK33 PCIe/V4 grind research | BLOCKED current endpoint residency/ABI; historical Gen1 x1 recovery review and timing hooks prepared | No new physical work | No FPGA or distributed proving gain |

OS and CPU model not restated in this handoff; warm-up/scored windows, full R6/RandomX campaign wall time and whole-system watts not reported. No external share counts. Generated historical mining-rate ledger unchanged.

## December 12 UTC — resident CUDA crossover and CPU controls

[Evidence and limits](../benchmarks.md#december-12-utc--resident-cuda-crossover-and-cpu-controls). Existing hardware; no new device inventory.

| Hardware / backend | Status and outcomes | Time and telemetry | Limits |
| --- | --- | --- | --- |
| RTX 3080 × 1, native current-PRL CUDA/AVX2 preparation | PASS 64/64 stock checks | Median device-ready 1.134 ms host, 0.136 ms resident; final 32 °C, 340 W cap | Prep-only; no measured power |
| RTX 3080 × 1, native current-PRL V3 resident search | PASS four arms × 32,768 candidates, four stock proofs verified each; release PASS | Resident pooled 781,502 candidates/s over 83.859 ms, warm host 281,375 over 116.457 ms; all-host 190,587 over 343.864 ms; shared setup 321.334 ms; full unit 11.667 s; final 33 °C, 340 W cap | Cold-start asymmetry, insufficient energy coverage, no pool shares |
| CPU target, official Zecnero rx/zecnero2 full JIT/base pages, two lanes | Offline 250K checksum PASS; exit 0/release | 815.5 H/s over 306.547 s compute; 636.387 CPU s; peak 63 °C, 2.313 GiB, zero cgroup swap | No live mining, no whole-system power |
| CPU target, Monero rx/0 full JIT/base pages, two lanes | 250K checksum PASS, carrier timeout/exit 1; release PASS | 935.8 H/s over 267.146 s compute; 558.994 CPU s; ~320 s exit prompt | Not qualified full-wall result; no live mining |
| CPU proof worker, unsigned R6 exact stock controls | 120% and 200% both proof/negative control/release PASS; separate 200% install refused before Quick | 157.355/90.675 s proof; 186.669/107.461 s full unit; failed install 4.1 GiB peak, zero swap limit | Installed runtime not qualified; confirmed compiler drift, exact output cause unknown |

OS/CPU model, separate warm-up, full CPU benchmark service wall, measured board/system watts not restated where applicable. Exact artifact pins and evidence seals in benchmark summary; generated historical mining-rate ledger unchanged. Windows, AMD and FK33 qualification unchanged.

## December 12 UTC — matched warmed CUDA and V4 proof profile

[Evidence and limits](../benchmarks.md#december-12-utc--matched-warmed-cuda-and-v4-proof-profile). Existing hardware, no inventory count change.

| Hardware / backend | Status and outcomes | Time and telemetry | Limits |
| --- | --- | --- | --- |
| RTX 3080 × 1, native V3 host vs CUDA-resident | PASS 4 arms × 1,572,864 repeated fixture candidates, 192 independently verified proof outcomes each; release PASS | Host 276,275 / resident 816,267 candidates/s; 11.386 / 3.854 s pooled scored walls (rounded); respective board energy 1,097.6 / 413.2 J; arm warm-ups 226.4/40.1/42.6/129.4 ms; shared setup 336.6 ms; session 15.684 s; full service 27.825 s; release 37 °C, cap 340 W | Fixed repeated stock work; sparse resident board samples; no shares or whole-system energy |
| RTX 3080 × 1, native V3 local pool mailbox | PASS 9,984 candidates to expected stock winner, independent reconstruction after release; separate synthetic ack | GPU interval 10.1395 ms, setup 100.9663 ms; full service/warm-up and power unreported | No live pool contact, submission or credit |
| CPU proof worker, retained SM86-origin V4 witness | Two offline generated proofs independently verified, corruption refused and release PASS | Verification wall 87.191325/87.684 s; proof unit 89.659/90.218 s; build 161.679/161.875 s | No new GPU/FK33 work, distributed comparison or mining rate |
| CPU build worker, unsigned R6 isolated compiler capture | Historical bytes matched; capture FAIL at path virtualization | Attended read-only smoke staged, no execution receipt | Installed runtime not qualified |

CPU model/OS, separate warm-up where not given, CPU power and full-system energy not restated. Source checkpoints and seals in benchmark summary; generated historical mining ledger unchanged.

## December 12 UTC — physical V4 wire Merkle and signed-job replay

[Evidence and limits](../benchmarks.md#december-12-utc--physical-v4-wire-merkle-and-signed-job-replay). Existing enrolled hardware, no inventory count change.

| Hardware / backend | Status and outcomes | Time and telemetry | Limits |
| --- | --- | --- | --- |
| CPU proof worker, stock V4 R8 recursive wire Merkle | Proof-bound 1,048,576 × 135 row capture; full CPU proof independently verified, corruption refused; release PASS | Stock tree 13.289959 s from ready rows, capture I/O outside interval | CPU class/OS/allocation, full proof wall and power not restated; no pool work |
| RTX 3080 × 1, SM86 CUDA V4 recursive wire Merkle | PASS 2,097,136 ordered digests/cap, 48 stock-verified openings, exit 0/release PASS | Cold init 0.180836 s, allocation/transfers/kernels/cleanup 1.832310 s; ready rows to verified 2.379272 s; ingest 7.083642 s; full GPU scope 18.703304 s; 31–35 °C, 340 W cap | One cold offline stage fixture, no warm/scored mining interval, board/system watts or full GPU-accelerated proof |
| Separate one-CPU stock oracle | Full reference array supplied | Tree 26.528 s; GPU + golden guarded scope sum 50.894131 s | Not speed baseline, no new device count |
| Native V3 local broker and signed-job delivery | One local stock proof, synthetic response, 35/35 offline pool tests | No new physical benchmark or live share count | Operator target/enrollment pending |
| CPU build worker, R6 | Read-only preflight PASS; attended smoke not executed | 62.580 MiB occupied swap, zero swap-in/out over 10 s | No new installed qualification |

Exact OS/CPU models, measured board/system power and separate warm-up/scored durations not reported beyond above. No new Windows, AMD, FK33 or distributed hardware results. Historical mining-rate ledger unchanged.

## December 12 UTC — V4 in-memory integration and CPU fallback

[Evidence and limits](../benchmarks.md#december-12-utc--v4-in-memory-integration-and-cpu-fallback). Existing hardware, no new inventory count.

| Hardware / backend | Status and outcomes | Time and telemetry | Limits |
| --- | --- | --- | --- |
| CPU proof worker, R9 stock V4 | Full proof independently verified; corruption refused; release PASS | Stage 13.180 s, native proof 85.488 s, verification and negative control 86.109 s | One retained witness, no mining |
| Same R9 extension, SM86 CUDA-designated carrier | Device selection FAIL (304), actual CPU fallback proof verified and corruption refused; release PASS | Stage 13.155 s, native proof 85.340 s, verification and negative control 86.065 s | GPU identity not established; zero GPU speed credit |
| CUDA startup-only diagnostic | First trace stopped before CUDA; corrected trace reproduced listener refusal, exit 0 and release PASS | No kernel or proof; duration not reported | Isolation successor not executed; policy unchanged |

Exact OS, CPU model/allocation, warm-up, full guarded unit walls and measured power not restated. No shares, new FK33, Windows, AMD or distributed qualification. Historical mining-rate ledger unchanged.

## December 12 UTC — Zecnero mainnet intake and attended smoke controls

[Evidence and limits](../benchmarks.md#december-12-utc--zecnero-mainnet-intake-and-attended-smoke-controls). Existing hardware, no new inventory count.

| Hardware / backend | Status and outcomes | Time and telemetry | Limits |
| --- | --- | --- | --- |
| CPU, pinned Zecnero miner | Two network-denied configuration dry runs exit 0/release PASS; chain and payout intake verified in developer evidence | 90 s live scope staged, not executed | Owner payout authorization pending; no live shares or rate; historical offline benchmark unchanged |
| CPU build worker, unsigned R6 | Attended smoke exit 1; original fixture reproduced one PID-limit hit; single-thread fixture exit 0/zero hits; release verified | Same 16 tasks, 25% CPU, 256 MiB for matched fixture | Smoke-only, corrected attended full smoke and installed runtime not qualified |
| R9 no-device isolation control | Systemd setup FAIL (226), before child execution; release verified | No GPU or proof execution | Embedded acceleration not qualified |

Exact CPU model, OS, active/full wall, warm-up and power not reported for these controls. No new measured mining throughput, GPU/FPGA/distributed hardware qualification or signed asset change.

## December 12 UTC — first Zecnero pool share and frozen R6 build

[Evidence and limits](../benchmarks.md#december-12-utc--first-zecnero-pool-share-and-frozen-r6-build). Existing hardware, no new inventory count.

| Hardware / backend | Status and outcomes | Time and telemetry | Limits |
| --- | --- | --- | --- |
| CPU worker × 1, two threads, official pinned Zecnero rx/zecnero2 miner, PPLNS | Live exact-worker share independently observed; exit 0/release PASS; local log empty | Intended 90 s canary; manager wall 101.335 s, CPU 179.655 s, peak memory 2.3 GiB, zero swap, 61 °C peak, 171 host samples | No qualified local rate, productive/warm-up interval, per-run share totals, watts or payout; 125 H/s ten-minute pool estimate is not run score |
| CPU build worker, unsigned R6 isolated namespace | Corrected smoke PASS; frozen build PASS, 959 staged files, no artifact mismatches, strict receipt verification and clean release | 14 min 9 s elapsed, 14 min 7.895 s CPU, 4.3 GiB peak, zero swap; 200% CPU, 14 GiB cap | No managed install, GPU execution, installed runtime or signing in this run |
| R9 no-device control | Network-only test reached child; exact mount set still FAIL 226 before child; release PASS | No GPU or proof execution; duration not reported | No embedded acceleration |

CPU model/OS and measured board/system watts not restated. Historical mining-rate ledger unchanged; no new GPU, FPGA, distributed or Windows hardware performance.

## December 12 UTC — R6 carrier diagnosis and public intake control

[Evidence and limits](../benchmarks.md#december-12-utc--r6-carrier-diagnosis-and-public-intake-control). Existing inventory unchanged.

| Hardware / backend | Status and outcomes | Time and telemetry | Limits |
| --- | --- | --- | --- |
| CPU build worker, unsigned R6 user-manager carrier | Two no-device bind controls FAIL pre-exec 226; PID 0/empty cgroup; frozen CPU ABI staging PASS | ABI planned 1 CPU equivalent, 1 GiB, zero swap; no execution | Managed install, ABI retest and installed runtime pending |
| CPU Zecnero rx/zecnero2 intake | Public-only identity and chain/pool gate PASS; 14 tests passed | Block age 398 s, not mining runtime | No new miner, shares, rate or payout |
| V4 CPU proof records / R9 no-device discriminator | Four retained verified proofs; five offline tests passed | Combined auxiliary and trace LDE/leaf 18.317–18.752 s, 21.34–21.52% of verified wall | Retained profiling only, no embedded GPU execution |

Exact model/OS, new active/full wall, warm-up and board/system power not restated. No changed physical hardware rates.

## December 12 UTC — R6 CPU ABI and NOID mapped density

[Evidence and limits](../benchmarks.md#december-12-utc--r6-cpu-abi-and-noid-mapped-density). Existing inventory unchanged.

| Hardware / backend | Status and outcomes | Time and telemetry | Limits |
| --- | --- | --- | --- |
| CPU worker, unsigned exact frozen R6 ABI | Stock validate-only PASS; wrong digest exit 2; overall exit 0/release PASS; separate supervisor patch five tests | 10.376 s full unit | No search/proof, installed runtime or GPU qualification |
| CPU synthesis worker / experimental NOID FK33-targeted generic Yosys mapping | First baseline timeout 124; R3 matched exit 0; banked arm exit 0; all released; both successors miss density gate | 120 s timeout; R3 arms 171/164 s, 1.5 GiB peak, zero swap; banked 105.551 s | No physical card, fitted timing, measured clock or mining rate; retained baseline |
| CPU RTL simulation / NOID | Resident and banked 40 stock digests per mode; 273 clocks/nonce | Simulation duration not reported | No physical throughput |
| R9 no-device / V4 CPU oracle | Mask pre-exec 226 reproduced; scopes released; 112 digests matched across seven widths | Wall time not reported | CUDA successor staged, uncompiled LDE source; no embedded GPU qualification |
| Native PRL kit / Zecnero telemetry | Offline kit PASS, 35 regression tests; 16 ZMR tests including final ACK drain | No live run | No new accepted shares, rate or payout |

Exact host CPU model/OS, separate warm-up/scored durations and measured board/system power not restated. Historical physical hardware rates unchanged.

## December 12 UTC — Zecnero live canary and sustained guard stop

[Evidence and limits](../benchmarks.md#december-12-utc--zecnero-live-canary-and-sustained-guard-stop). Existing inventory; no new devices.

| Hardware / backend | Status and outcomes | Time and telemetry | Limits |
| --- | --- | --- | --- |
| CPU × 1, Core i9-9900K / Ubuntu 24.04 inventory host, two threads, pinned XMRig Zecnero rx/zecnero2 PPLNS | Corrected canary PASS, 5 jobs, 1 protocol accepted / 0 rejected, worker activity corroborated | 43.663 s full wall; 12.236 s dataset ready; 830.9 H/s 10-second sample, 63 °C peak | No qualified memory peak, payout, full-window rate or watts |
| CPU × 1, two-thread Zecnero sustained qualification | Released partial, exit 1, direct reclaim +575 pages; 13 jobs, 7 protocol accepted / 0 observed rejected; worker share corroborated | 119.351 s vs intended 600 s, 11.730 s dataset ready, final 979.0 H/s 10-second sample, 59 °C peak, 2.31 GiB kernel peak, sampled swap 0 | Exact host/OS not restated; no sustained pass, complete final counts, payout or watts |
| R6 build worker / V4 no-device CUDA | R6 pair lock refusal before build; CUDA nested mount refusal; release verified | R6 0.827 s; CUDA duration not reported | No installed runtime or GPU execution |
| CPU trace worker / Zecnero v2 light-mode interpreter | Three stock digests/commitments passed, 24 programs/49,152 iterations, exit 0/release | 13.841 s unit, 1.13 s driver, 268,024 KiB RSS; native compiler p95 81.3 µs/program | FPGA 160.08 H/s modeled only, no physical FPGA/combined acceleration |
| CPU RTL simulation / NOID | Hybrid and cube-square stock parity, released; density gate missed | 273 clocks/nonce retained in simulation; no runtime restated | No fit, card or power measurements |

No separate productive/scored duration, stale counts or measured system power reported for live CPU runs; no matched gain or new hardware count.

## December 13 UTC — cooperative PRL audit and R6 successor

[Evidence and limits](../benchmarks.md#december-13-utc--cooperative-prl-audit-and-r6-successor). Existing inventory unchanged; retained physical evidence audited, no new device run.

| Hardware / backend | Status and outcomes | Time and telemetry | Limits |
| --- | --- | --- | --- |
| GPU-only vs GPU+FPGA, native cooperative current-PRL diagnostic; exact models/count, OS and prototype build not restated | Four matched pairs (8 arms); 1,310,720 candidates and 160 independently verified stock proofs per mode; report and 102 inputs checked locally | GO→last proof 7.389 vs 6.744 s pooled, +9.58%; full evidence wall 52.484 vs 416.910 s; useful-bracket GPU board energy 640.434 vs 575.192 J | No new run, sustained mining or exact pool counts; FPGA/host/system energy, temperatures, warm-up and active-search wall not reported. Full evidence wall is not release timestamp. |
| CPU build/ABI worker, exact unsigned R6 successor | Both builds exit success; 5 outputs match, release verified; 24 hash-locked deps; 17 regressions; positive/wrong-digest ABI PASS, exit 0/released; disposable managed import/uninstall fixture PASS | Durations, CPU model/OS, power not restated | No installed GPU or real system-manager installation qualification |
| No-device V4 OCI / offline LDE-FRI scorer | Positive SIGABRT, PID 0/empty cgroup; negative not started; 3 tests PASS, 128 openings, 22,912 field evaluations | No runtime or power restated | No integrated CUDA or new physical rate |

No additional device count, AMD, Windows or distributed throughput established.

## December 13 UTC — R6 managed installation and offline accelerator controls

[Evidence and limits](../benchmarks.md#december-13-utc--r6-managed-installation-and-offline-accelerator-controls). Existing device inventory unchanged.

| Hardware / backend | Status and outcomes | Time and telemetry | Limits |
| --- | --- | --- | --- |
| CPU worker / exact unsigned R6 successor | Actual no-device managed import, stock preflight, help and uninstall PASS; exit 0, seal verified, PID 0/cgroup absent; earlier predispatch refusal and two failed invocations retained | PASS 22.135 s full unit; failed units 0.123 s and 16.118 s | CPU/OS and power not restated; no GPU work |
| One RTX 3080 / R6 installed qualification | Exact package imported; CHECK exit 2, overall exit 1/released; no quick or proof; scoped fix six tests PASS offline | Existing 340 W cap unchanged; wall and measured watts/temperature not restated | Blocked before GPU work; no installed GPU runtime score or pool work |
| CPU / V4 LDE stock shadow and host ABI | 7 groups, 35 refusals, 128 openings and 128 corrupted-leaf refusals; separate C11 20,512 values/416 digests, ten negative controls; Rust/C 17,296 words/144 digests/128 openings, async four cases | Time/power not restated | CPU-only parity, no integrated CUDA, hardware/OS not restated |
| CPU / current-PRL retained compact crossover | Five paired repeats, 6,144 ordered digests and three proof hashes per repeat; native AVX2 32.623 ms median vs local service 12.261 ms excluding transport/core | Archived FPGA core 56.755 ms at 155.556 MHz, six exchange intervals 191.580 ms including core; modeled serial sum 203.841 ms | No new FPGA run, model/OS/watts/warmup not reported; no matched overall improvement; warm PCIe held |
| CPU / RandomX stock-derived crossover | Compile-only exit 0, released | 14.115 s full unit | No scored CPU workload or displacement rate |

Offline two-job replay 11/11 and warm suite 21/21; retained 28,672 eligible tiles, three proof identities, no new physical rollover. No new accepted/rejected/stale pool counts, hardware power or sustained active/scored windows. No new AMD, Windows or distributed-host result.

## December 13 UTC — R6 installed RTX 3080 qualification

[Evidence and limits](../benchmarks.md#december-13-utc--r6-installed-rtx-3080-qualification). Existing physical inventory unchanged; one card tested, not a new device count.

| Hardware / backend | Status and outcomes | Time and telemetry | Limits |
| --- | --- | --- | --- |
| One RTX 3080 / exact unsigned R6 native FP8 installed offline fixture; OS version and CPU not restated | PASS, exit 0; 200 attempts, one fresh wrapped proof independently verified, corrupted control refused; managed uninstall, empty final GPU roster, absent cgroup, five free locks | 0.715 s search; 129.121 s full invocation; existing 340 W cap preserved | No separate warm-up/scored or proof-only duration, measured watts/temperature, live shares or sustained rate reported; no public-pool or other hardware qualification |

Exact archive SHA-256 `f5345b3a9ea1a4ccafea2534581aac4471bfc58bfe494b79ee81e64db285a1a8`. Prior installed CHECK failure preserved; superseded by the completed scoped run. No new AMD, Windows, FK33 or distributed-host benchmark. Nine package tests and release review readiness are software/maintainer gates, not hardware scores.

## December 13 UTC — RandomX host crossover and fused CUDA compile

[Evidence and limits](../benchmarks.md#december-13-utc--randomx-host-crossover-and-fused-cuda-compile). No new inventory count.

| Hardware / backend | Status and outcomes | Time and telemetry | Limits |
| --- | --- | --- | --- |
| Two CPU hashing cores / stock-digest-checked RandomX v2, simulated local FK33 scheduler | PASS six arms in 0/1/2/2/1/0 simulated device order: 924.0/911.2/914.7/931.8/914.5/939.6 CPU H/s; one-card displacement 1.39–2.67%, two-card 0.83–1.01%; all 37 guards passed, released | Six 10 s useful arms, 60 s total, setup 11.609 s, full 84.442 s; CPU peak 58 °C, zero service swap/full PSI | CPU model/OS not restated, no separate warmup or measured watts, no pool work or physical FPGA. Timely-discounted combined projections 1,056.96–1,060.30 / 1,189.12–1,206.25 H/s are modeled only. |
| One CPU core / paced real compiler no-VM local scheduler | 24 stock schedules × five oracle checks PASS; serial 2,018 vs paired 2,044 timely of 2,048 offered per mode; CPU per timely slot 105.591 vs 111.384 µs; serial retained | 64 warm / 512 scored ticks per arm at 1,280 Hz, four arms; actual full wall, power, CPU/OS not restated | No hashing, live shares or FPGA execution; no paired stock rerun |
| CPU compile worker / V4 fused SM86 LDE/leaf | Compile exit 0, three cubins, both fused symbols and runtime linkage verified, manager/cgroup release | Duration, CPU/OS, watts not restated | Compile-only, zero GPU execution; no physical acceleration |

No new measured FPGA, AMD, Windows, distributed-host or integrated CUDA performance. Existing card inventory and performance graphic unchanged.

## December 13 UTC — RandomX arithmetic and finite-memory gate

[Evidence and limits](../benchmarks.md#december-13-utc--randomx-arithmetic-and-finite-memory-gate). Existing physical inventory unchanged.

| Hardware / backend | Status and outcomes | Time and telemetry | Limits |
| --- | --- | --- | --- |
| Host-only RandomX v2 Icarus / generic Yosys xcup primitive | 688 vectors per serial/ring arm PASS; first mapping frontend failure, corrected mapping both exit 0; serial/ring LUT 2,280/7,249, FF 795/2,833; three locks released | Simulated transfer 56 clocks, II 55/11; no wall/warm-up or power reported | CPU/OS not restated; no fitted clock, physical FPGA or shares |
| Host-only RandomX radix-4 RTL and finite HBM replay | 688 vectors PASS; 21-context replay 1,536 samples / 590,306 ordered retirements retained in four arms; exit 0 | Simulated 28-clock transfer, II 10; assumed 200 MHz and 60/120 HBM clocks; charged 145.71/145.69 and 112.50/115.09 H/s modeled | No radix-4 mapping, actual card throughput, hardware watts, wall/warm-up or pool counts; misses 160.08 target |
| CPU compile worker / V4 split/fused SM86 comparator | Compile exit 0, split/fused symbols and runtime linkage verified, cleanup; four offline scorer controls plus three receipt-binding controls PASS | Compile/full wall, CPU/OS and power not restated; planned 16 alternating pairs per role not executed | No GPU access or measured device acceleration; isolation and device admission pending |

No new measured AMD, Windows, distributed-host or physical FPGA benchmark. Historical graphic unchanged.

## December 13 UTC — RandomX mapped resource gate and CUDA isolation

[Evidence and limits](../benchmarks.md#december-13-utc--randomx-mapped-resource-gate-and-cuda-isolation). No new inventoried physical devices.

| Hardware / backend | Status and outcomes | Time and telemetry | Limits |
| --- | --- | --- | --- |
| CPU host / RandomX v2 21-context causal replay and cache census | PASS, 590,306 ordered retirements, equal matched traffic; cache only 10/5,898 reuse | 4.189 s replay, 0.448 s census; hypothetical 200 MHz, 60/120 HBM clocks, charged model 147.981/115.107 H/s | No actual card, watts or pool counts; host model/OS and warm-up not restated |
| CPU host / Yosys xcup radix-2 vs radix-4 | Both exit 0, 688 vectors, 7,249/6,346 LUT and 2,833/1,813 FF; released | 38.215 s GO to release; simulated transfer 56/28, II 11/10 | Not routed frequency or physical rate; no measured watts |
| CPU host / AXI3 HBM and integrated context/arithmetic | Synthetic protocol PASS; 17 integrated ordered retirements; octant map PASS 22,427 LUT/17,079 FF/88 RAM32M16; hot-bank inference FAIL before primitive verification | 142 directed integration cycles; octant GO to release 18.111 s; other wall times not restated | Eight logical ports not physical qualification; capacity shortfall, hot-bank coverage and full fit open; no shares or watts |
| CPU host / V4 SM86 qualification | Read-only OCI inspector exit 0; four fence controls PASS; new ELF static acceptance exit 1 held | Eight-second inspector; compile/warm/scored time and watts not restated | No GPU execution, cleanup or acceleration; earlier ELF retained |

No new AMD, Windows, CPU mining, distributed-host or physical FPGA performance rows. Prior physical ledger and historical graphic unchanged.

## December 13 UTC — RandomX vendor bank and stock VM context

[Evidence and limits](../benchmarks.md#december-13-utc--randomx-vendor-bank-and-stock-vm-context). No new physical inventory or mining benchmark.

| Hardware / backend | Status and outcomes | Time and telemetry | Limits |
| --- | --- | --- | --- |
| CPU host / RandomX hot-bank structural map and AMD UNISIM | Corrected one bank 19 URAM288; 102,144 mask/enable and 1,995 read/idle checks; vendor 21 pages/42 rows/168 masked updates PASS; outer exit 127 retained, sealed log predicates independently passed | 6.048 s GO to terminal; three locks released | No board, fitted timing, measured watts or pool work; eight-bank 152 URAM projection only |
| CPU host / one mapped netlist lane plus seven behavioral context lanes | Compile PASS, watchdog STOP, no vendor verdict | 40 s envelope (not actual duration); full I/O PSI 0→6.34, released | No attribution, physical memory or context qualification |
| CPU host / stock RandomX RTL and native oracle | Five-instruction and two-context stock states match; latter seven stock retirements, six contests and zero stale retirements; packed FP, FDIV operand path and CFROUND controls PASS | 1.403/1.339/1.401 s for dual-context/packed FP/FDIV; CFROUND integration 2.435 s; 28 clocks / II 10 simulated | Behavioral hot memory, synthetic peer; derivative not mapped; no physical rate |
| CPU host / packed binary64 add/sub | 1,060 packed rows / 2,120 words, four rounding modes PASS, three simulated clocks / II 1 | 0.093 s wrapper; no mining warm-up/scored time | No mapped resource count, physical frequency, power or integrated memory-form conversion |
| CPU host / V4 CUDA isolation | Attended exact empty residual removal and independent absence check exit 0; fresh no-device diagnostic staged | Duration not restated | No GPU execution; isolation and separate admission remain |

CPU model/OS, measured watts/temperature, shares/proofs and mining warm-up/scored duration not restated or not applicable to these offline scopes. No new AMD, Windows, distributed-host or physical FK33/GPU result; historical graphic unchanged.

## December 13 UTC — RandomX resident contexts and owner-local reads

[Evidence and limits](../benchmarks.md#december-13-utc--randomx-resident-contexts-and-owner-local-reads). No new physical inventory or mining measurement.

| Hardware / backend | Status and outcomes | Time and telemetry | Limits |
| --- | --- | --- | --- |
| CPU host / RandomX packed FP xcup size map | 4,136 logic LUT / 514 FF / 128 CARRY4 / 2,212 MUXF; exit 0 but area screen FAIL (3,173 LUT) | Size only; clean release | No fitted frequency or power |
| CPU host / stock FP and RTL simulation | 520 raw-word add/sub cases + 304 conversions, 784 multiply pairs / 1,568 words, 21 ordered shared FP retires, exact stock writebacks and selective cancellation PASS | Three/four simulated transfer clocks, II 1 for isolated paths; full-wall times not restated | Multiply/shared integration unmapped; no physical FPGA |
| CPU host / stock control and resident logical memory RTL | Native branch trace 5,526 rows; resident branch six GPR matches; five-word integer/memory 14 matches; two contexts 24 matches, six terminals, two drops; cancel/drain PASS | 10/17, 24/36, 28/36 fresh/held simulation clocks respectively | Behavioral memory, retained witness, partial VM; no physical HBM |
| CPU host / matched owner-local read RTL | Both arms 24 exact GPR banks and five additional barrier controls PASS; younger retirement 9→3 or 21→3 clocks; nine metadata bits, no payload added | Directed reply spacing 5/17 simulated clocks; full-wall not restated | Not a physical speedup; matched frontend map staged, no size result |

No measured watts, temperature, host model/OS, mining warm-up/scored period, shares or proof outcomes reported/applicable to these offline scopes. No new physical FPGA, GPU, AMD, Windows or distributed-host qualification.

## December 13 UTC — RandomX resident admission and stock instruction prefix

[Evidence and limits](../benchmarks.md#december-13-utc--randomx-resident-admission-and-stock-instruction-prefix). No new physical inventory.

| Hardware / backend | Status and outcomes | Time and telemetry | Limits |
| --- | --- | --- | --- |
| CPU host / RandomX matched two-owner generic size map | Both exit 0, 3,706/3,218 logic LUT, 1,298/1,281 FF, unchanged memory leaves; three locks released | 46.254 s GO to terminal | Not fitted frequency or complete VM map |
| CPU host / four-owner logical memory and resident admission RTL | 262,144 beat origins; 17 publications, five early; replacement, frames, cancellation and barriers PASS; nine stock banks, seven invalid frame offers | Drain at cycles 14/20, replacement at 23; atomic image admission at 42 in 70-clock fixture; 733 captured bytes | No physical ports, devices or four-owner map |
| One affined CPU / native diagnostic frame encoder | Three exact positive frames, paired output, 16 negative controls; initial compile refused, corrected exit 0 | 32 warmups per block; 256 samples/arm; local file median 10.2925/5.330 µs, ready-bank 99/87 ns; full runner wall not restated | Not production link or mining throughput |
| CPU host / detached EARLY RTL and native stock light oracle | Three modeled requests/seven beats, zero detached publications; 384 dynamic native PC steps, 99 events, 64-byte item, seven negative controls | 34 simulated ticket clocks; native full wall not restated | Oracle separate from resident execution; no physical dataset claim |
| CPU host / resident RandomX prefix RTL | PCs0–13 bounded PASS, 50 full-bank matches and nine persistent stores latest fixture; cancels and load error controls; prior syntax refusal retained | 120 clocks positive open-to-stop, 421 fixture clocks; 28-clock divide returns | Stops at PC14, no full iteration, physical HBM, fit or rate |

CPU model/OS, watts, temperature, mining warm-up/scored duration, shares and proofs not reported/applicable to these scopes. No new physical FPGA, GPU, AMD, Windows or distributed-host benchmark. Historical graphic unchanged.

## December 13 UTC — RandomX resident stock bytecode image

[Evidence and limits](../benchmarks.md#december-13-utc--randomx-resident-stock-bytecode-image). No new physical inventory.

| Hardware / backend | Status and outcomes | Time and telemetry | Limits |
| --- | --- | --- | --- |
| CPU host / RandomX v2 resident RTL with behavioral AXI peer | PASS one captured decoded image; 384 positive retirements, four cases, 1,104 exact banks, 78 accepted STORE effects; PC384 holds, error/cancel controls pass | 2,487 positive simulation clocks; 7,688 across four cases; wall time and power not reported | Not complete VM iteration, DATASET, hash, FPGA mapping, physical HBM or mining |

No DATASET join, scratchpad epilogue, repeated iteration, full hash, full-card mapping, fitted timing, physical HBM or FK33 device run established. CPU model/OS, wall time, mining warm-up/scored interval, watts, temperature, proof/share outcomes not reported or inapplicable. No new physical PRL, FP8, Windows, AMD or distributed-host qualification; historical graphic and signed releases unchanged.

## December 13 UTC — RandomX three resident iterations and CUDA diagnostic

[Evidence and limits](../benchmarks.md#december-13-utc--randomx-three-resident-iterations-and-cuda-diagnostic). No new physical inventory.

| Hardware / backend | Status and outcomes | Time and telemetry | Limits |
| --- | --- | --- | --- |
| CPU host / RandomX v2 resident RTL and behavioral AXI | Exact stock dataset claim/XOR PASS; 1,536 banks, 97 stores across fixture; demand vs causal EARLY 2,558→2,491 clocks at modeled 64-clock first beat | 10,643 total simulated clocks | Not physical HBM or mining rate |
| CPU host / RandomX resident AES and scratch epilogue | Native AES software/instruction parity 16 rounds, 54 RTL round events; first initialized iteration exit PASS, 1,536 banks, 96 prior STOREs across four arms | 16 mixer clocks; 10,518 final epilogue fixture clocks | No mapping or board power |
| CPU host / RandomX carried resident execution | Second and third initialized iterations through dataset and acknowledged scratch exit PASS; 384 instructions per positive image; third exit three arms, 1,152 banks and 297 scratch events; error/cancel drain PASS | Second prologue 26 clocks, second-bytecode held fence 2,491 clocks, second-exit fixture 15,660 clocks; third-exit full wall and clocks not reported | No fourth prologue, full loop/hash, timing, physical HBM or FK33 use |
| CPU host / no-device CUDA isolation diagnostic | Actual attended run exit 1 before GO; no counters, probe output or verdict; independent release confirmed | 8.010 s full invocation | No GPU execution, no isolation qualification; offline correction pending |

Host model/OS, watts, temperature, warm-up/scored mining intervals, proof and share counts not reported or inapplicable. No new physical AMD, NVIDIA, Windows, CPU mining, distributed proof or FPGA benchmark. Historical graphic and signed release preserved.

## December 13 UTC — RandomX digest-loaded jobs and scratch initialization

[Evidence and limits](../benchmarks.md#december-13-utc--randomx-digest-loaded-jobs-and-scratch-initialization). No new physical inventory.

| Hardware / backend | Status and outcomes | Time and telemetry | Limits |
| --- | --- | --- | --- |
| CPU host / RandomX v2 resident session RTL | One OPEN, three completed iterations; 3,456 exact banks across three arms; error/cancel preserve two exits | 7,675/7,632/7,634 modeled clocks | No fourth prologue or full hash |
| CPU host / digest intake and independent stock RTL | 5,772-byte frame, eight SHA KATs; second independent image 384 banks, 91 scratch events, 26 stores; exact four-ACK exit, 1,152 banks across three arms | 11,622 receive + 120 digest + 385 seal clocks; second positive exit 2,666 clocks | No physical transport or resource map |
| CPU host / sequential and canceled replacement RTL | 768 exact banks, two independent reseeded jobs, 128-case gate; negative frames preserve seal; actual modeled drain and duplicate-response poison controls | 2,547/2,672 OPEN-to-drain clocks; cancel terminal after 12 clocks | Not a program chain or device execution |
| CPU host / stock AES scratch RTL | Two 1 KiB prefixes; 90 RAM checks, 101 stores/99 ACKs; separate four-line hot/cold boundary pass; cancel controls | First/last/completion 1/16/17 prefix; boundary positive 55 clocks | Not full 2 MiB fill or physical HBM |
| CPU host / SM86 compile/static and no-device OCI diagnostic | Compact ELF/cubins emitted, disassembly SIGSYS then static verifier refusal; compact variant parked. R2 exit 1 missing pids.max before GO, release confirmed; seven offline coverage checks pass | Full wall not restated | No GPU execution, isolation verdict or device admission |

CPU model/OS, actual watts/temperature, active/full wall, mining warm-up/scored interval and proof/share outcomes not reported or inapplicable. No new physical GPU, AMD, Windows, CPU mining, distributed proving or FK33 benchmark.

## December 13 UTC — RandomX full scratch and shared AES ingress

[Evidence and limits](../benchmarks.md#december-13-utc--randomx-full-scratch-and-shared-aes-ingress). No new physical inventory.

| Hardware / backend | Outcomes | Time and telemetry | Limits |
| --- | --- | --- | --- |
| CPU host / RandomX v2 scratch/init/prologue RTL | Full 2 MiB stock match, 65,536 writes and ACKs; integrated first stock iteration 384 banks, 99 operations, 24 stores, four exit ACKs | Isolated fill about 111 s wall; integrated fill report 417,806 modeled clocks | Behavioral hot/cold memory, host stock metadata; no physical HBM |
| CPU host / Yosys xcup shared ingress | Cast refusal, OOM at 2 GiB, then matched successful maps 23,072→11,608 LUT and 13,611→5,950 FF | Full replay identical 4,325,100,000 ps simulated time; mapping wall not restated | Ingress only, excludes scratch, HBM and VM; no routed clock or watts |
| CPU host / stock RandomX v2 light oracle and host lowering | 12/12 official hashes; eight diagnostic frames, 3,072 descriptors; eight terminal CPU boundaries exact | Median light hash 168.11 ms; five cache seeds 1.542 s overall; full wall not restated | Not sustained mining or full RTL chain |
| CPU host / HashAes1Rx4 RTL prefix finalizer | 64/64 output bytes match, negative controls pass; separate exact 2 MiB terminal CPU scratch | 12 clocks after final beat; full wall not restated | Full-length RTL finalizer not run; no FPGA hash |

CPU model/OS, actual watts/temperature, warm-up/scored mining intervals and share/proof outcomes not reported or inapplicable. No new physical AMD, NVIDIA, Windows, distributed proving or FK33 mining qualification.

## December 13 UTC — RandomX stock finalizer and dataset provisioning

[Evidence and limits](../benchmarks.md#december-13-utc--randomx-stock-finalizer-and-dataset-provisioning). No new physical inventory.

| Hardware / backend | Outcomes | Time and telemetry | Limits |
| --- | --- | --- | --- |
| CPU host / stock RandomX v2 finalizer RTL | Exact 2 MiB CPU terminal scratch, 32,768 input beats, 64-byte output and recombined stock digest | 163,863 simulated clocks | CPU-generated input and prefix; not FPGA full hash |
| CPU host / generic xcup maps | Two 85 s timeouts; successful VM/arithmetic and adapter maps; one-copy partial budget 65,166 LUT/30,786 FF/66 DSP | Map wall otherwise not reported | Excludes ninth channel, physical storage/shell/intake/finalization; no fit/timing |
| CPU host / logical Overflow9, SQLite and behavioral AXI3 | Reduced 512 B, 128 B, 64 B, 1,024 B and 33,280 B scopes; exact native tail; scoped ACK/flush and revoke controls. Raw bridge 69 B/68 results; 64-ID exhaustion | Host wall not reported | Full manifest, full transfer, ID reuse and physical memory open |
| CPU host / stock oracle and resident RTL | Seven seed matches; three-iteration terminal controls; native CPU 2,048-iteration predecessor and exact RTL successor entry | 196 clocks/seed; 7,675/7,632/7,634 terminal clocks; 12,917 entry clocks | CPU predecessor; no successor retirements or complete FPGA program |

Host model/OS, watts, temperature, mining warm-up/scored intervals, proof/share counts not reported or inapplicable. No new physical AMD, NVIDIA, Windows, CPU mining, distributed proving or FK33 qualification.


## December 13 UTC — RandomX resident overlap and shared arithmetic

[Evidence and limits](../benchmarks.md#december-13-utc--randomx-resident-overlap-and-shared-arithmetic). No new physical inventory.

| Hardware / backend | Outcomes | Time and telemetry | Limits |
|---|---|---|---|
| CPU host / RandomX v2 native-backed resident RTL | Program-1 two complete autonomous iterations, 768 retirements, 164 scratch ACKs, 38 bytecode stores, eight epilogue ACKs | 4,973 OPEN-to-terminal / 17,499 seed-to-terminal simulated clocks | CPU predecessor and behavioral sparse memory; no full hash |
| CPU host / two-context shared RTL | 768 stock retirements per arm; 14 cold reads, 3 cold writes per arm in authentic cold fixture; cancellation parity | 60-cycle peer: 6,102→3,302; 120-cycle peer: 7,122→4,022 simulated clocks | Not physical H/s |
| CPU host / generic xcup component maps | Shared add/sub 8,272→4,581 LUT, 1,028→584 FF; shared multiply 2,830→1,863 LUT, 1,232→686 FF, 48→24 DSP; integer product parity 1,706 trace records | Shared add/sub 3,302 retained clocks; multiply 3,362 clocks; integer common product unchanged | Partial boundaries, not fit or clock; integer map pending |
| CPU host / vendor URAM models and modeled AXI00 | Two 19-URAM banks, six behavioral siblings, 13 accepts/11 retires; high-aperture observer six beats/24 refusals; scoped tail three typed returns/two publications | Dual issue both arms 10 retirement clocks; other wall not reported | No physical high-aperture result; old low-block archive not a new run |

Model/OS, measured watts/temp, mining warm-up/scored window, shares/proofs and active/full wall not reported or inapplicable. No new physical device qualification.


## December 13 UTC — RandomX eight-bank context and shared keyed AES

[Evidence and limits](../benchmarks.md#december-13-utc--randomx-eight-bank-context-and-shared-keyed-aes). No new physical inventory.

| Hardware / backend | Outcomes | Time and telemetry | Limits |
| --- | --- | --- | --- |
| CPU host / RandomX v2 modeled AXI00 and RTL | Stock tail/full bank match, four ACKs before commit; shared endpoint error/cancel and owner handoff pass; queue three writes/two ACKs both arms | Last input 41→6 clocks; final ACK 58→57, first route 24 both | Not physical HBM or safe full-dataset ID reuse |
| CPU host / xcup component maps and keyed AES RTL | 42→16 DSP per VM; shared AES 14,844→9,658 LUT, 2,102→1,076 FF; exact two banks/four ACKs | 33→50 pair simulated clocks, 22-clock second owner wait; mapping wall not reported | Area/latency tradeoff; no mining rate |
| CPU host / disjoint component inventory | 155,198/158,934 LUT, 133 RAM32M16 each; separate intake 4,123 LUT/1,407 FF | Mapping wall not restated | Not whole-card fit or two-owner intake |
| CPU host / eight vendor-model URAM banks | 21 logical owners, 16 masked writes, 149 retires, two cancellations, 152 logical URAM instances | Compile 4.55 s, simulate 8.36 s; stage RSS 850,912/305,808 KiB | Physical routing, timing and complete stock vendor-model integration pending |

Host model/OS, board/system watts, temperature, active/full wall except stated stages, mining warm-up/scored interval, proofs/shares not reported or inapplicable. No new hardware benchmark; R6 physical result remains the previously qualified one-RTX-3080 offline run, not a new measurement.


## December 13 UTC — RandomX continuous vendor-bank execution and paired exits

[Evidence and limits](../benchmarks.md#december-13-utc--randomx-continuous-vendor-bank-execution-and-paired-exits). No new physical inventory or hardware qualification.

| Hardware/backend scope | Outcome | Duration | Limits |
|---|---|---|---|
| CPU host / stock RandomX v2 Icarus RTL, eight vendor hot-bank models | One continuous two-iteration session, 768 retirements, 198 scratch events, eight ACKs | VVP 55.39 s; fences 2,486 clocks each; exit clocks 2,538/2,554 | Modeled cold backing; one OPEN, no reseed; not physical FK33 |
| CPU host / two logical RandomX v2 RTL contexts, same eight banks and modeled cold peer | Paired bytecode through stock epilogues; 768 retirements, eight typed ACKs, both exact banks | VVP 47.57 s; bytecode 3,302 clocks, exit stage 347 clocks | No scratch restore; two contexts not two devices; paired continuation open |
| CPU host / stock reference helper | Both paired next-entry witnesses bound; missing lane independently matches 2,050 bits | Wall not restated | Reference only; no paired RTL continuation yet |

Host model/OS, full-wall time beyond reported stages, measured watts and temperature not restated/not measured; mining warm-up/scored interval and share/proof counts inapplicable. No new physical HBM, fitted timing, actual H/s or efficiency. Historical hardware rows unchanged.


## December 13–14 UTC — RandomX paired continuous iterations and shared seed intake

[Evidence and limits](../benchmarks.md#december-1314-utc--randomx-paired-continuous-iterations-and-shared-seed-intake). No change to physical inventory or device qualification.

| Hardware/backend scope | Outcome | Duration | Limits |
|---|---|---|---|
| CPU host / Icarus stock RandomX v2, two logical contexts and eight vendor-modeled banks | Two continuous iterations each, 1,536 exact retirements and 16 exit ACKs, 310 hot/39 cold final rows | VVP 82.05 s; continued exit 365 simulated clocks | One OPEN, no scratch restore; modeled cold memory, not two physical devices |
| CPU host / RandomX v2 shared BLAKE2b RTL and generic xcup map | Three exact seed publications, two revoked out of five accepts; 25,324→14,569 LUTs, 8,532→4,349 FFs | 196 clocks/compression; two offers by clock 404; mapping wall not reported | Native CPU terminal witnesses, harness-supplied full-count authority; no physical fit/timing |
| CPU host / stock native reference and two scoped RTL successor intakes | Two 5,944-byte images; 384 words and one held launch each; canceled partial image refused, peer completes | Full invocation wall not reported | No successor fetch/execution, full-length RTL hash or mining |

Host model/OS, total wall outside stated stages, measured power/temperature not restated/not measured; mining warm-up/scored duration and proof/share counts inapplicable. Prior physical device measurements unchanged.

## December 14 UTC — RandomX paired independent successor execution

[Evidence and limits](../benchmarks.md#december-14-utc--randomx-paired-independent-successor-execution). No change to physical inventory or qualification.

| Hardware/backend scope | Outcome | Duration | Limits |
|---|---|---|---|
| CPU host / stock RandomX v2 RTL, two logical successor contexts | Both native entry banks match; three modeled cold bursts and one vendor hot line; original scorer refusal retained and additive score passes | 45 simulated clocks | No bytecode in prologue fixture; no rerun for score correction |
| CPU host / native stock reference | Missing successor witness: 384 retirements, 72 scratch accesses, 22 stores; second trace re-scored file-only | Full wall not reported | Native reference only; no dataset claim |
| CPU host / RandomX v2 RTL shared vendor hot context and finite cold peer | 768 exact successor retirements, 146 hot commands, 138 hot and 11 cold rows | 2,832 simulated clocks | Scoped entry states, both PC384 fences; no dataset/exit, not physical FPGA throughput |

Host model/OS and active/full wall not restated; warm-up/scored mining duration, proof/share counts inapplicable, power/temperature unmeasured. No new physical hardware qualification; existing device rows and historical performance graphic unchanged.

## December 14 UTC — RandomX host verifier and compiler

[Evidence and limits](../benchmarks.md#december-14-utc--randomx-host-verifier-and-compiler). No new physical device inventory or mining qualification.

| Hardware/backend scope | Outcome | Duration and limits |
|---|---|---|
| CPU host / stock RandomX v2 reference and host verifier | 12/12 stock digests, wrong-digest and incremental/EOF controls pass; stalled producer inner exit 124, no stdout; producer exit 7 blocks publication | Offline fixtures, full wall not restated; no new sustained CPU H/s |
| CPU host / C++ flat dependency-store compiler | 408 exact program comparisons, 16 ABBA arms; CPU 63.36→52.78 µs/program; paced 2,048/2,048 timely each, 95.520→87.494 µs/timely program | Per-program times, not full wall or physical transfer |
| CPU host / Python SCP1 parser/cache and diagnostic CLI | 128 exact frames; 787 differential cases; one-shot CLI 32 exact frames and 20 refusal executions | Cold frame 1,634.06→1,288.12 µs CPU; CLI 45.777→47.702 ms CPU regression, original retained |
| FK33 target / component sum and modeled replication | 144,443/148,179 mapped logic LUT subtotal; projected 164,297/168,033 with ingress and intakes | Not fitted, no card rate or timing |

Host model/OS, physical CPU count for isolated tests and total invocation wall not restated; mining warm-up/scored duration, share/proof counts, measured watts and temperature unavailable or inapplicable. Prior hardware rows remain unchanged.


## December 19 UTC — RandomX/ZMR routed digest leaf diagnostic

[Evidence and limits](../benchmarks.md#december-19-utc--randomxzmr-routed-digest-leaf-diagnostic). No new physical inventory or device qualification.

| Hardware/backend scope | Outcome | Time and telemetry | Limits |
| --- | --- | --- | --- |
| CPU-host Vivado 2026.1 / production FK33 target / RandomX v2 ZMR digest leaf | Matched baseline 1606 vs build `d3dd18b7`: 4,744→4,477 LUT, 6,434→6,429 FF; WNS +0.576→+0.402 ns; hold +0.020 ns and pulse +2.225 ns unchanged; zero failing endpoints | 5.000 ns constraint in both arms; 17 reports verified and archived per handoff; active/full wall and host model/OS not reported | Diagnostic route only, native and manager exit 1 on intended epoch-census refusal; connectivity/timing per cell unverified; no physical card measurement |

No mining warm-up/scored window, shares/proofs, watts, temperature or hash rate measured or applicable. Existing 28 physical/host measurement records remain unchanged; no new row fabricated for an unprogrammed device.

## December 19 UTC — Quantus offline telemetry collector qualification

[Evidence and limits](../benchmarks.md#december-19-utc--quantus-offline-telemetry-collector-qualification). No new physical inventory or measurement.

| Hardware/backend scope | Outcome | Time and telemetry | Limits |
| --- | --- | --- | --- |
| Historical single FK33 / third-party RushMiner Quantus snapshot | Offline reporter: 12 tests and two saved examples passed; saved-data adapter: six tests passed. Saved projection: 100.7 MH/s miner-reported, 203 accepts, 3 rejects. | Historical sample; active/full wall, warm-up/scored time, host OS, exact backend version/bitstream, temperature, hardware errors and watts not supplied for projection. | No new card execution, independently credited pool work, live telemetry or Sidecar acceleration. |

The existing 28 measurement records are unchanged. The historical projection does not justify a new measured hardware row or performance graphic.

## December 20 UTC — FK33 XDMA output-product diagnostic

Production VU33P target, host-only Vivado 2026.1 output-product generation: exit 0, 60.706 s service runtime; no physical card exercised, no GPU comparison, power or mining outcome. The generated-output and release review remains pending; parent synthesis held. No new hardware measurement row. [Evidence and limits](../benchmarks.md#december-20-utc--fk33-xdma-output-product-diagnostic).
