# Historical homepage snapshot — December 4, 2026

This is the previous public README from commit [45227bb8](https://github.com/Zombiekilla25/project-sidecar/commit/45227bb8df062d4755adba9db1c7087e10bb0cdb), preserved during the December 5 status update. Its dated results and checklists describe the artifacts and release state at that time. It is not the current release checklist.

See the [current homepage](../../README.md) and [December 5 clean-user diagnostic summary](../run-logs/2026-12-05-linux-beta-reproducibility.md) for the latest documented release blocker. The older same-Cargo-home build results below do not establish reproducibility across a different dependency directory. References to remaining approvals or signing in this snapshot are historical.

---

<p align="center">
  <img src="../../assets/project-sidecar-logo.png" alt="Project Sidecar" width="512">
</p>

# Project Sidecar

**Giving your hardware a new lease on life.**

Project Sidecar is developing open-source software to help existing hardware work better together, starting with a cryptocurrency miner designed to keep NVIDIA RTX 30-series graphics cards useful for mining Pearl (PRL) after its upcoming FP8 mining update. Our longer-term goal is to combine CPUs, GPUs and available memory across computers, with optional FPGA acceleration.

## Why Project Sidecar?

Our long-term proposal is to let separate computers and accelerators cooperate, so search work can continue while another system handles proving. The illustration below shows that proposed architecture; those distributed proving and FPGA capabilities are not part of the current beta.

![Concept illustration of distributed mining: an Octominer GPU rig searches while separate computers and an FPGA are proposed to handle proving. The lower panel compares measured one-GPU and three-GPU private Testnet2 runs on one rig; it is not a measurement of distributed proving.](../../assets/sidecar-distributed-mining.png)

*The architecture is a proposal, not a shipped feature. The measured panel reports private Testnet2 results from one versus three GPUs on a single rig (18 versus 21 accepted shares and about 14,180 versus 16,492 difficulty-weighted work units per second). It does not measure cross-computer proving, FPGA acceleration, public-pool mining, or the proposed architecture as a whole.*

## What are we trying to do?

Many miners are concerned that their older graphics cards will no longer be able to mine Pearl after the update. We're working on software that allows those cards to perform the required calculations, even though they lack native FP8 hardware.

Our first goal is simple: **get a working miner into people's hands.** We can improve its speed later.

## Where are we now?

**In development — not yet available for download.**

## December 4 — Development progress

**The final Linux beta successor has passed its reproducible build, installation and offline hardware checks. It has also produced independently accepted private Testnet2 work, but the complete qualification remains open.**

- **Linux beta:** The exact R3g2 successor completed two native builds with all five outputs byte-identical, positive and negative ABI controls, and fresh isolated installation/setup with mining disabled. On one RTX 3080, the installed offline quick matched 33,920 arithmetic-oracle words over 200 attempts (261.33 attempts/s); an independent verifier accepted the fresh proof and rejected a corrupted control. The subsequent private Testnet2 run produced one independently accepted share and zero verified stale shares before a GPU process-lifecycle observer stopped it after 111.531 seconds. Cleanup passed. This is not a completed mining qualification, and the local scorer did not finish. The next step is to correct and qualify the observer without weakening device ownership checks, then complete a fresh bounded campaign. No public-pool result or commercial hashrate is claimed. Redistribution clearance, release signing and publication approval remain open. [Release tracking](https://github.com/Zombiekilla25/project-sidecar/issues/15).
- **FPGA research:** A windowed Pearl permutation timing successor completed out-of-context routing at 150 MHz: +0.963 ns setup slack, +0.010 ns hold slack, all 64,682 routable nets routed, zero routing or DRC errors; 46,004 LUTs, 26,956 registers and 48 DSPs. Separate linked INT8 and W4A8 accelerator fixtures also passed out-of-context routed timing at 150 MHz. These are component implementation results, not system-level timing closure or physical performance. No new bitstream was programmed; engineering-sample licensing remains unresolved. [FPGA research](https://github.com/Zombiekilla25/project-sidecar/issues/4).
- **Windows and multi-host development:** The RTX 5060 development host has booted with 32 GB RAM and its development status relay recovered automatically after login. Mixed-memory stability and physical Windows mining qualification remain open. This is infrastructure progress, not shipped distributed mining or Windows support.
- **Product direction:** The first beta will prioritize a simple terminal-based Linux miner with CPU-assisted proving. A future local-first Sidecar Hub will manage enrolled clients on other computers through secure pairing, automatic hardware discovery, native monitoring and user-controlled resource scheduling. Windows, HiveOS, RabidOS and additional accelerators are follow-on targets. Mandatory third-party monitoring applications are not part of the intended user experience. The Hub/client architecture is a roadmap goal, not a released feature.

**No public miner download is available yet.** Prior internal candidate qualification remains valid for those exact artifacts; it does not qualify the current successor.

### December 3 — Development progress (evening update)

**The first Linux beta has passed internal hardware qualification. Its public-release successor is still being qualified; no download is available yet.**

- **Linux beta:** The earlier exact R3g candidate passed 169 package checks, reproducible builds, isolated installation/setup, RTX 3080 arithmetic, proof verification and removal. Its 780.686-second private Testnet2 phase produced 14 independently verified accepts, one stale rejection and two job rollovers. The subsequent R3g2 seed passed 188 packaged tests, and all five native outputs matched byte-for-byte across two independent build roots. Installer recovery and unsupported-GPU dispatch were corrected. A final successor archive has been assembled; its exact native build pair, ABI checks, installed physical qualification and independent proof verification are still pending. Host resource-watchdog interruptions have delayed the final build. Redistribution clearance, signing and owner publication approval remain outstanding. [Release tracking](https://github.com/Zombiekilla25/project-sidecar/issues/15).
- **Multi-GPU mining:** In a separate Ubuntu 22.04 component campaign, matched 660-second private Testnet2 runs with complete drain produced 18 versus 21 accepted shares on one versus three GPUs, and approximately 14,180 versus 16,492 difficulty-weighted accepted work units/s (+16.3%), with zero rejects and zero unresolved candidates in both runs. A later matched pacing campaign reduced three-GPU stale candidates from 20 to four but reduced accepted work/s and accepted work per sampled board joule by 12.4%. In that later comparison median proof-queue wait fell from 26.037 s to 0.120 ms, native proving from 26.329 s to 25.132 s, and enqueue-to-durable-receipt time from 51.292 s to 25.284 s. The paced arm spent 90.632 s waiting for authenticated credit return across 17 intervals. An event-driven successor is staged; its physical performance is unmeasured. These are private-network results, not commercial TH/s or whole-system energy measurements. [Performance tracking](https://github.com/Zombiekilla25/project-sidecar/issues/12).
- **AMD:** A physical ASUS RX 6600 XT passed two bounded OpenCL arithmetic pulses (718 total launches and 10,805,248 reference-checked 32-bit words) and a 12-pair Pearl arithmetic canary; all four winning openings matched an independent CPU verifier. Later matched low-load fixture comparisons measured 80% less operand-upload data and 85% less readback data with the optimized variants, with identical reference results. Fusion improved kernel timing, but required safety rests dominated end-to-end timing. Sustained higher-power testing, warm-load cooling response, live mining throughput, pool-accepted work per joule and multi-card scaling remain unqualified. These are separate component tests, not AMD support in the first Linux beta.
- **FPGA and AI:** Both eight-lane Goldilocks modular multiplier designs closed routed timing at 150 MHz on the production VU33P target. Schoolbook used 128 DSP48E2s, 7,300 LUTs and 10,459 registers (+2.522 ns setup / +0.007 ns hold); Karatsuba used 96 DSP48E2s, 7,709 LUTs and 11,227 registers (+2.363 ns setup / +0.009 ns hold), saving 25% of the DSPs. A composite INT8 QNN fixture also closed at 150 MHz. Four-context Pearl x⁷ RTL matched 4,024 reference values across 1,006 batches for both multiplier profiles, and an operand-cache functional regression passed. A corrected PoseidonHash reference RTL run matched all 29 comparisons. A separate shift/add MDS software-equivalence check matched 3,288 row outputs, four stock permutation vectors and 64 seeded permutations. Optimized integrated permutation RTL, MDS RTL qualification, BRAM/HBM integration and physical execution remain open. No new FPGA bitstream has been programmed; engineering-sample licensing is unresolved. [FPGA research](https://github.com/Zombiekilla25/project-sidecar/issues/4).
- **Multi-host development and Windows:** A separate Ubuntu 24.04 WSL2 development environment successfully executed bounded CPU-only RTL and reference tests on another computer. One CPU reference replay checked 6,432 candidate pairs and 1,644 openings in approximately six seconds. This establishes development offload, not distributed mining acceleration or native Ubuntu installer equivalence. An RTX 3060 is visible in the WSL guest; native CUDA qualification remains pending. Earlier RTX 5060 identity checks passed, but physical Windows qualification on that host is paused pending stability testing. A second physical prover has not qualified. [Distributed computing tracking](https://github.com/Zombiekilla25/project-sidecar/issues/13).
- **Beyond mining:** Our [founding vision](../../docs/vision.md), [engineering roadmap](../../docs/roadmap.md), [network security architecture](../../docs/security-architecture.md) and [vulnerability disclosure policy](../../SECURITY.md) describe secure, user-controlled cooperation across CPUs, GPUs and FPGAs for mining, AI and other useful compute.

The initial beta remains focused on individually qualified Linux GPU mining with CPU-assisted proving. Standalone CPU-only mining, broader hardware support, independent public-pool acceptance and distributed acceleration are follow-on work, not prerequisites for this first release. No public download is available yet.

### Earlier engineering milestones

**December 2 — exact R3f installed quick (internal, one RTX 3080):** The exact sealed source candidate completed two clean source builds with all five generated outputs byte-identical; CPU ABI positive and wrong-digest controls passed. An isolated install and setup wizard passed with mining disabled. The installed offline quick checked 33,920 arithmetic-oracle words and completed 200 M16/N16/K1024 attempts in **0.765283 s (261.34 attempts/s)**; one fresh proof passed the unchanged verifier and a corrupted proof was refused. Declared fixture accounting was **68.51 million reference units/s**, not commercial FP8 TH/s. Sampled GPU-board energy was 74.58 J over 0.797 s of telemetry; CPU/system energy and sustained mining efficiency were not measured. This evidence is internal-only and does not open the ordinary installer.

- **December 2 — RTX 3080 reference-geometry measurement:** A short physical SM86 run completed 22 deterministic M64/N64/K1024 candidates (4,194,304 protocol work units each) at **51.71 attempts/s** and **216.884 million protocol work units/s**. The 66 CUDA events matched the CPU oracle with no fallback; six fresh proofs passed the unchanged stock verifier. Summed device-kernel events measured **54,788,096 MACs in 4.971296 ms (11.021 GMAC/s)**. This is an offline fixture, not sustained mining or pool acceptance. Commercial TH/s equivalence is unestablished, and integrated GPU energy was not measured.

- **December 2 — RTX 3080 fixed-work reference-geometry search:** A source-pinned offline run completed **2,048 M64/N64/K1024 candidates** (4,194,304 protocol-accounting units each; **8.590 billion total**) in **41.839 s active search**: **48.949 attempts/s** and **205.308 million protocol-accounting units/s**. The 6,144 CUDA events matched the CPU oracle with no fallback; summed device kernels measured **5,100,273,664 MACs in 0.501186 s (10.176 GMAC/s)**. Sixteen first-hit proof files passed the unchanged stock verifier, and 16 corrupted controls were refused. Sampled GPU-board energy was **4.746 kJ over 44.364 s** of observer coverage; peak GPU temperature was 63 °C. This was a bounded offline fixture, not pool mining or a sustained proof-rate result; accepted mining work is null. No commercial TH/s conversion is established.

- We've successfully tested the required calculations and verified mining proofs on RTX 3080 cards in our local test environment.
- Our first RTX 3080 FP8 share has been accepted by our own test pool using real Pearl test-network work.
- **November 28 breakthrough:** An RTX 3080 passed our first one-hour FP8 mining test, recording 59 accepted shares on our own synchronized Testnet2 pool. On November 29, the eight-hour aggregate private-pool stability campaign completed, including two watchdog interruptions and guarded resumptions.
- **November 29 (evening):** RTX 3060 (12GB), 3060 Ti (8GB) and 3070 (8GB) passed physical CUDA arithmetic checks on retained fixtures, including parallel operation on a mining rig. Subsequent short live tests on all three models produced independently verified private Testnet2 shares using a separate computer for proving. At that stage, sustained multi-GPU throughput and acceleration gains were unqualified; the separate December 3 result above is the subsequent bounded comparison.
- **Historical RC6b binary-package result:** The internal RC6b package passed 15-minute and 60-minute private Testnet2 runs on one RTX 3080, recording 43 verified shares and zero rejects across both runs. Its offline suite passed 64/64, and clean install/uninstall checks passed. The old binary package was not cleared for redistribution. This historical binary-package status is separate from the R3f source-only rights review below; it does not establish public clearance for the current candidate.
- **November 29 breakthrough:** A retained witness sent from one computer to another over an authenticated LAN connection produced a fresh proof accepted by the unchanged official verifier. This established cross-computer proof generation for one offline fixture; subsequent live private mining tests demonstrated the remote proving path on three additional Ampere models. Sustained acceleration remains unverified.
- Windows support and broader cooperation between multiple computers are in development.
- In a matched offline CPU proving test, four threads delivered 64.83 independently verified proofs/hour versus 37.98 at two threads (+70.7%). All eight fresh certificates passed a separate unchanged verifier. This measures single-host proof throughput, not mining throughput, standalone CPU-only mining or distributed acceleration.
- The exact R3f source-only Ubuntu 24.04 package passed 169/169 regressions, a five-output two-root build pair, fresh ABI controls, isolated install/setup, offline quick, one 780.85-second idle-only private Testnet2 phase on one RTX 3080 (12 accepts, 0 rejects, 2 rollovers), and uninstall. Its source-only rights review found no unresolved external permission request; its manifest remained internal-only.
- The exact profile-bearing R3g source candidate has 934 manifest entries; clean extraction, all source checks, 169 regressions, the 330-reference payload audit, exact two-root build pair and ABI controls passed. Isolated installation/setup and the installed RTX 3080 offline quick passed with fresh-proof verification and corrupt-proof rejection. The q8d6 internal idle-only sequence then passed a 780.686-second private Testnet2 phase on one RTX 3080: 14 independently verified accepts, one stale rejection, two rollovers, and clean uninstall/idle restoration. The exact manifest remains `internal_only`; this evidence does not clear redistribution, enable the ordinary installer, or authorize publication.

- **December 1 RC6h private stability:** The exact internal source candidate completed a 3,600.50-second private Testnet2 phase on one RTX 3080: 80 independently verified shares accepted, 1 stale share rejected, 12 durable epoch closures across 11 rollovers, 50 independently verified accepted candidates after changed job and pool generation, and zero worker failures. GPU ownership was restored and the scoped endpoint stopped. This is private Testnet2 evidence, not public-pool acceptance.
- Its separate offline quick passed 33,920 arithmetic-oracle words and produced a fresh proof accepted by the unchanged verifier (46.35 s proving, 9.19 s verification); the corrupted-proof control was rejected. These fixture timings are not mining throughput.
- A retained-fixture offline prover comparison verified 8/8 fresh proofs and rejected 8/8 corrupted controls. After excluding cold verifier startup, serial measured 85.08 verified proofs/h versus 83.44 for overlap; both paired comparisons favored serial. The result shows no overlap throughput gain.
- A separate two-thread, offline native-columns16 full-proof comparison produced 8/8 fresh certificates accepted by the unchanged verifier. Stock measured 31.35 verified proofs/h versus 30.89 for columns16; the experimental candidate was slower in all four matched pairs and saved only 97 MiB (1.2%) peak RSS. It was not promoted; stock remains the default. [Full comparison on issue #12](https://github.com/Zombiekilla25/project-sidecar/issues/12#issuecomment-7329986138).

Independent public-pool acceptance is unconfirmed, and no public miner release is available. R3f's exact internal qualification was bounded to 780.85 seconds on one idle RTX 3080; it does not establish longer-duration stability.

**December 2 — exact R3f private qualification (idle-only):** The installed internal candidate completed 780.85 seconds on one RTX 3080: **12 independently verified private Testnet2 accepts, 0 rejects, 2 job rollovers, 9 stale-proof cancellations, and 0 worker failures**. It completed 30,568 CUDA attempts (39.15 attempts/s); seven accepted candidates came from changed job contexts. Median queue-to-durable-verified-ack was 79.16 seconds, including verifier/receipt time rather than pure proof latency. Sampled GPU-board energy was 87.42 kJ over 832.49 seconds including setup and teardown; CPU/whole-system energy was unavailable. The rig returned to idle. This is bounded internal idle-only evidence, not multi-GPU or public-pool qualification.

## First Linux beta checklist

The first beta targets Linux x86-64 on Ubuntu 24.04, with GPU and CPU operating modes qualified separately on the exact source package. List only individually qualified NVIDIA RTX 30-series models. Testnet2 is the private qualification network. A CPU proving benchmark does not qualify standalone CPU-only mining. The current R3g pool entrypoint refuses CPU-only mining dispatch, so R3g does not claim standalone CPU-only mining support.

- [x] Exact R3f two-root build reproducibility, source-entry checks, CPU ABI positive and negative controls.
- [x] Isolated exact-artifact installation and setup wizard; mining stayed disabled during setup.
- [x] Installed offline quick: exact arithmetic oracle, independently verified fresh proof, corrupt-proof rejection, sanitized report.
- [x] Bounded internal idle-only private Testnet2 phase on one RTX 3080: 12 accepted, 0 rejects, 2 rollovers, 0 worker failures; isolated uninstall passed.
- [x] Source-only rights and dependency-notice review found no unresolved external permission request for the reviewed allowlist.
- [x] R3g exact two-root build, ABI, selected RTX 3080 identity/parity, isolated installation/setup, installed offline quick and cleanup uninstall/idle restoration passed on the profile-bearing archive. This remains internal qualification only.
- [x] Complete exact R3g internal idle-only qualification: reproducible build pair, ABI controls, isolated installation/setup, RTX 3080 offline quick, 780.686-second private Testnet2 phase (14 independently verified accepts, 1 stale rejection, 2 rollovers), clean uninstall and idle restoration. This is an internal qualification result, not public release authorization.
- [x] R3g2 seed: 188 packaged checks and five byte-identical native outputs across two independent build roots; final successor archive assembled. This is not exact final artifact qualification.
- [x] Exact final R3g2 successor native build pair, ABI controls, fresh isolated installation/setup, physical RTX 3080 offline arithmetic and independent fresh/corrupt proof controls passed.
- [ ] Complete the exact R3g2 private Testnet2 mining qualification and final installed lifecycle. First campaign stopped early on a GPU observer lifecycle check; one independently accepted share and cleanup were recorded.
- [ ] Complete redistribution/notice clearance and release metadata/signing for the exact final public artifact, then obtain owner approval. Internal-only artifacts remain gated.
- [ ] Document and qualify the supported GPU mining and CPU-assisted proving modes on the exact public artifact. Standalone CPU-only mining is unsupported in R3g and is separate post-beta work.
- [ ] Qualify crash recovery separately. The tested R3f receipts establish the bounded graceful lifecycle only.
- [ ] Publish only after the final manifest/installer gates pass and the owner approves.

The exact public-release gate remains closed despite completed internal R3f and R3g qualification and R3g2 seed reproducibility. The earlier internal R3g hardware evidence is one RTX 3080 in idle-only mode; it is not transferable to the final R3g2 successor. Other models and production-owner operation are not qualified by that receipt.

## Post-beta development goals

- [x] Complete a bounded sustained three-GPU remote-mining comparison with independently verified work (December 3; +16.3% accepted work/s).
- [ ] Improve multi-GPU efficiency, qualify additional proof capacity and scale beyond three GPUs.
- [ ] Qualify authenticated distributed proving across enrolled computers.
- [ ] Develop a secure local-first Hub and lightweight clients with automatic discovery, pairing, reconnect and native resource monitoring.
- [ ] Confirm compatibility and accepted work with an authorized independent public FP8 pool. No compatible public endpoint has been verified; public-pool acceptance is not a first-beta requirement. Testnet2 results do not count as public-pool acceptance. See [issue #10](https://github.com/Zombiekilla25/project-sidecar/issues/10).
- [ ] Qualify standalone CPU-only mining, including search, proof generation, independent verification and private Testnet2 work.
- [ ] Develop Windows/RTX 50-series, AMD, HiveOS and RabidOS support.
- [ ] Continue FPGA/FK33 research after separate licensing and qualification.

## Planned support

| Hardware and software | Goal |
| --- | --- |
| Ubuntu 24.04 x86-64 / individually qualified NVIDIA RTX 30-series model | Exact-artifact qualification required for each supported model; public distribution gate remains closed |
| Linux CPU-only mining | R3g entrypoint refuses this mode; no CPU-only mining support is claimed for this candidate |
| Other RTX 30-series models | Not qualified on exact R3g artifact; evidence from other source packages is not interchangeable |
| Ubuntu 22.04 / RabidOS, Windows, AMD, FPGA | Outside this candidate's supported scope |

The Testnet2 beta is intended to be free to use with no developer fee. Do not distribute the current internal-only source candidate; its ordinary installer remains gated.

We plan to leave overclocking and power tuning to existing tools such as HiveOS, RabidOS and MSI Afterburner.

## What's next?

1. Get Pearl mining working on RTX 30-series cards.
2. Test more graphics cards and improve performance.
3. Make the miner easy to install and use.
4. Develop shared CPU and GPU acceleration across multiple computers.
5. Explore additional mining algorithms and a browser-based monitoring dashboard, with FPGA acceleration as a lower-priority research direction.

## Follow our progress

- [Founding vision](../../docs/vision.md)
- [Engineering roadmap](../../docs/roadmap.md)
- [Network security requirements](../../docs/security-architecture.md)
- [Development roadmap and issues](https://github.com/Zombiekilla25/project-sidecar/issues)
- [Releases](https://github.com/Zombiekilla25/project-sidecar/releases)
- [Detailed engineering history](../../docs/milestones/2026-11-28-readme-history.md)
- [Technical reports](../../docs/milestones/)

**Our goal is to make the hardware you already own useful for longer.**
