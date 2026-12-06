# Pearl mainnet with SRBMiner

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

Seventeen focused offline tests cover configuration, version pinning, device mapping, contention, cleanup, a simulated reconnect, unexpected child exit, and console formats. The CLI read-only check can verify the real executable and GPU identity without connecting to a pool. Sustained mainnet work, the exact live telemetry format and pool-side rate reconciliation remain qualification items.

Actual redacted output from the read-only interface check on Ubuntu 24.04 with an RTX 3080 and the official executable. The example configuration used a reserved hostname and made no pool connection.

```text
PRL mainnet | verified SRBMiner-MULTI 3.9.3 executable and configured physical GPU
PRL mainnet | SRBMiner-MULTI 3.9.3 | PearlHash | backend fee 2% | idle
Pool-observed rate and accepted work: unavailable (no pool-side observation).
No owned mainnet session is running.
```

For a short diagnostic, `start --diagnostic-console` keeps bounded, redacted representative console lines in the private session directory. The file separates startup and autotune, connection events, work notices, rate and share reports, and faults. Those labels describe console observations. Autotune rates do not count as work. Compare actual work and share evidence with pool observations before reporting an end-to-end result.

The live console canary identified the selected GPU's `#index` line and the current `Hashrate` summary. The CLI displays rolling 1-minute, 15-minute, 1-hour, and 6-hour values separately. The canary did not preserve the actual heading for the trailing counts, so those cells are omitted. Explicit backend share acknowledgments and pool-side statistics remain separate.

### Partial live qualification

The live 142.046-second RTX 3080 attempt used the `e7d35e1` overlay, adapter SHA-256 `7d1bf62bfdaec6dc912251e8021da96344c6c5a21ed79cc5fae447122a4ffcfd`, and a separately issued one-use allocation. It verified an owned CUDA context and three backend share acknowledgments. Warm-up ended early when the combined GPU guard refused. Its last retained reading was 74°C, and the exact failed predicate was unavailable. The terminal state and postflight show the owned workload released. No sustained qualification score is available. [Live measurement report](https://github.com/Zombiekilla25/project-sidecar/issues/49#issuecomment-7458357744)

The later source records individual GPU stop predicates and captures the failing readings where available. It has offline coverage and was not part of the live attempt. The official 3.9.3 `--gpu-intensity` option is documented generically. There is no documented PearlHash RTX 3080 duty or watt guarantee in the versioned parameters. The hardware power-limit and tuning options modify GPU settings and require a separately authorized control and restoration path. [Versioned backend parameters](https://github.com/doktor83/SRBMiner-Multi/blob/3.9.3/Parameters)
