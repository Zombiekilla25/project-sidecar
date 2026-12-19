# Pearl mainnet with SRBMiner

> [!WARNING]
> The sequence-2 release index expired on December 13, 2026. Wait for a renewed, verified index before installing. Keep signature and expiration checks enabled. See the [verification notice](release-verification.md).

This successor adds `prl-mainnet` to the released Sidecar source CLI. It uses PearlHash through a separately installed official [SRBMiner-MULTI 3.9.3](https://github.com/doktor83/SRBMiner-Multi/releases/tag/3.9.3) executable. The backend charges 2%, and pool fees depend on the operator. The first implementation targets Ubuntu 24.04 x86-64 and one NVIDIA SM 8.6 GPU with CPU mining disabled. The existing native workflow is available as `sidecar fp8-testnet2`. Pearl mainnet’s FP8 activation remains unset in the [chain parameters](https://github.com/pearl-research-labs/pearl/blob/master/node/chaincfg/params.go).

## Apply to the published source

Verify the [published source archive](https://github.com/Zombiekilla25/project-sidecar/releases/tag/1.3.6-rc6i-r3g2-linux-alpha-source-candidate) SHA-256 is `6db8ec9d887ac5e9f7bd629e406c9f630350b0475da6c0044c1b010177d5879b`. Extract a new development copy and apply the patch from inside that copy. The patch is based on the archive’s CLI. The public repository base for this overlay is `b859c388e7e49a344de88a79c8b29a7c5cd15dba`.

```sh
git apply --check /path/to/project-sidecar/patches/prl-mainnet-srbminer.patch
git apply /path/to/project-sidecar/patches/prl-mainnet-srbminer.patch
python3 -B -m unittest discover -s tests -p test_prl_mainnet.py -v
```

Run from the patched source with `./sidecar`. This development checkout has local changes beyond the signed source manifest. Production installation requires a separately assembled and qualified successor.

## Configure and operate

```sh
./sidecar prl-mainnet config
./sidecar prl-mainnet check
./sidecar prl-mainnet start --confirm-pool-connection --seconds 2100
# In a second terminal:
./sidecar prl-mainnet status
./sidecar prl-mainnet stop
```

The prompt asks for the GPU UUID, the absolute path to the official executable, the pool transport, hostname and port, your payout address or pool account, and your worker. The executable digest must be `a66cb7eabe2ef1d75d97b16be8e9bfac2740e533d04966288f4158101ad69314`. The default pool password is the conventional public placeholder `x`. The backend exposes its command arguments to privileged process inspection. Use a mining payout address and public worker parameters here.

The controller shares native Sidecar’s owner locks and checks the selected UUID and PCI address against both inventories. The command keeps clocks and power settings as configured and verifies that the enforced power limit remains stable. An admitted bench run can use `--expected-limit-w` to bind the exact cap. Start runs in the foreground. Ctrl-C or the matching session’s stop request shuts down the owned child. For a managed hardware bench run, use the host’s existing external watchdog and resource controls.

SRBMiner handles pool reconnects with a five-second delay and a finite give-up setting. The Sidecar supervisor ends the session on prolonged loss of work or telemetry, a hardware fault, an ownership violation, or backend exit. After fixing the problem, use an explicit start to create a fresh session. The console parser exposes supported observed values with timestamps. It labels missing and stale fields, and displays the requested ten-second report cadence separately from the unknown backend averaging window. Pool-side counters and rates require a separate pool observation.

Config is under `${XDG_CONFIG_HOME:-$HOME/.config}/sidecar/prl-mainnet.json` and observations are under `${XDG_STATE_HOME:-$HOME/.local/state}/sidecar/prl-mainnet/`. To remove the development mode, stop the session and remove the patched source checkout. Keep or remove its private config and observations independently of the existing Sidecar install and the separately installed miner.

## Qualification status

The exact overlay at `d3d6182940586336065643040e996c4f60d71c7b` applied cleanly to a fresh extraction of the published archive. All **17 focused tests passed**. The extracted adapter SHA-256 was `9aaf7241e44bddf07954d4dc43cfa76be9a6d5dc165e81fcf210a6cb9b7e0fe5`, the same adapter bytes used for the completed 220 W live run recorded in [merged PR #59](https://github.com/Zombiekilla25/project-sidecar/pull/59).

One RTX 3080 on Ubuntu 24.04 with SRBMiner 3.9.3 reported **108.997 TH/s** time-weighted across **1,790.186 seconds (99.45%)** of the 30-minute scored interval after five minutes of warm-up. Sidecar attributed **17 accepted, 0 rejected and 0 stale backend acknowledgments** to that interval. Independent Kryptex counters and rate were unavailable. Mean GPU-board draw was **209.66 W**, peak board temperature was **69°C**, and the original **340 W** cap was restored. Pool reconnects occurred. The rate is the separately installed miner’s measurement for current-mainnet PearlHash, not FP8 Testnet2 hashrate.

Actual redacted output from the Ubuntu 24.04 read-only interface check with an RTX 3080 and the official executable. The configuration used a reserved example hostname. [Original interface capture in issue #49](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7457558595)

```text
PRL mainnet | verified SRBMiner-MULTI 3.9.3 executable and configured physical GPU
PRL mainnet | SRBMiner-MULTI 3.9.3 | PearlHash | backend fee 2% | idle
Pool-observed rate and accepted work: unavailable (no pool-side observation).
No owned mainnet session is running.
```

For a short diagnostic, `start --diagnostic-console` keeps bounded, redacted representative console lines in the private session directory. The file separates startup and autotune, connection events, work notices, rate and share reports, and faults. Those labels describe console observations. Autotune rates do not count as work. Compare actual work and share evidence with pool observations before reporting an end-to-end result.

The live console canary identified the selected GPU's `#index` line and the current `Hashrate` summary. The CLI displays rolling 1-minute, 15-minute, 1-hour, and 6-hour values separately. The canary did not preserve the actual heading for the trailing counts, so those cells are omitted. Explicit backend share acknowledgments and pool-side statistics remain separate.

### Earlier diagnostic runs

| Evidence | Exact source and result |
| --- | --- |
| Initial live attempt | The `1112791` overlay launched the pinned SRBMiner backend on one RTX 3080. The initial parser recognized no progress and stopped at its observation deadline. [Terminal report](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7458173485) |
| Console diagnostic | The `cf7811c` diagnostic captured the selected `#0` line, the current `Hashrate` row, and one explicit backend share acknowledgment. That evidence isolated the parser mismatch. [Console finding](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7458280904) |
| Live parser fix | The `e7d35e1` overlay used adapter SHA-256 `7d1bf62bfdaec6dc912251e8021da96344c6c5a21ed79cc5fae447122a4ffcfd` under a fresh one-use allocation. The adapter ended after **142.046 s** at the combined GPU guard. The last retained valid sample was **74°C**. The failing readback was unavailable. The owned process exited and the GPU compute roster cleared. [Live measurement report](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7458357744) |
| Later source | `07fb793` labels rolling rates separately and leaves unlabeled counter columns uncredited. `4da2e43` records the individual guard predicate and available trigger readings. These changes were not in the earlier 142-second receipt. The subsequent 220 W run used the exact adapter hash above. [Merged PR #50](https://github.com/Zombiekilla25/project-sidecar/pull/50) |

The live fix recorded 12 backend warm-up rate samples with a median of **121.665 TH/s** and a range of **120.89–123.23 TH/s**. The bounded raw console independently preserves two of those aggregate rows and all three selected-GPU accepted-share acknowledgments. These acknowledgments are backend observations. The Kryptex start and end queries both returned HTTP 200 with no matching worker or timestamped chart points. This interrupted warm-up did not measure a sustained rate or efficiency. The later 220 W run is the baseline above. [Qualification disposition](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7458388976)

The live evidence manifest SHA-256 is `48187bdb8f457ff4dcd75d398eaf03a163738ba6cf2a5b09a466c530787711c8`. The raw logs and receipt are in the private campaign handoff.

No follow-up run is scheduled at the same load. The 3.9.3 documentation lists a generic `--gpu-intensity` option. Applicability as a process-only load bound for this PearlHash/NVIDIA combination remains unverified. A later run requires a verified process-only lower-load mode or an owner-controlled per-board cap with exact ownership, readback, and restoration. [Versioned backend parameters](https://github.com/doktor83/SRBMiner-Multi/blob/3.9.3/Parameters)

## Unsigned PRL1 customer installer successor — December 6, 2026

The separate assembled source archive SHA-256 `b1cb7758ed64649f7a22eb221783ba61442a43d3e99c4ff4a29d4e28d899bf31` integrates explicit current-mainnet PRL (external SRBMiner) and native FP8 Testnet2 choices. Fresh extraction passed **28/28 focused tests**; the manifest verified 957 files and the payload audit covered 330 references. A real PRL host preflight passed. Ordinary unsigned installation refused both modes; the published predecessor's signed index also failed the archive-digest check for both modes, leaving disposable homes empty. The managed install/lifecycle fixture exercised configuration, status, stop, removal under lock, rollback and user-config preservation using isolated trust, native build/ABI and GPU/backend test doubles. No compiler, GPU workload or mining session ran in this fixture. The completed live RTX 3080 baseline above is adapter evidence, not a physical qualification of this successor archive.

Remaining gates are the exact successor native build pair and ABI, artifact-specific technical and redistribution qualification, and separate V3 signing/publication approval. The published signed beta and its release assets remain unchanged. [PR #50 verification record](https://github.com/Zombiekilla25/project-sidecar/pull/50) · [Issue #49](https://github.com/Zombiekilla25/project-sidecar/issues/49).


### Unsigned PRL1r5 preflight and adapter candidate — December 7 UTC

[Reported checkpoint](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7469547530): six focused seed-pair runner tests passed against unsigned PRL1r5 archive prefix `763b0bd7`, manifest `bd898db9`, compiler inputs `8026ad00`. Independent extraction passed source/compiler-input and base-host checks, disclosing SRBMiner 3.9.3 and its 2% backend fee. Ordinary unsigned PRL install and PRL via FP8 build-only entry refused without customer files. Separate adapter candidate passed 19 local tests (including inert PTY lifecycle); explicitly fee-marked disconnects do not latch customer pool offline, positive job/connection requires selected owned CUDA context, genuine disconnect/fault/thermal and 90 s watchdog remain. Evidence prefixes `25a512b3` and `656a6c93`; full source/seals pending. No fresh compiler pair, ABI, GPU/pool run or signing; five native pins and exact final artifact qualification remain. Prior measured runs and signed beta unchanged.
