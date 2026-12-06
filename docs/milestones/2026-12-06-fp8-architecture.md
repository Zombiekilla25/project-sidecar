# RTX 3080 native FP8 throughput investigation

## What the control measured

The private Testnet2 control admitted searches for 1,800 seconds after a five-minute warmup. Its launch cohort finished 196 unique eligible tickets, each carrying 16 × 16 × 1,024 = 262,144 work units. Dividing 51,380,224 units by the 1,800.029-second wall gives **28,544.10 eligible work units/s**. The independent pool ledger contains 35 scored acceptances at compact share bits `0x1e0fffff`, giving **20,388.67 target-weighted accepted work units/s**. One submission was rejected. Six additional accepted proofs originated in warmup.

The stock V4 Rust verifier evaluates the committed device policy and then checks the little-endian 256-bit jackpot against the inclusive bound `B = min(T × h × w × k, 2²⁵⁶ − 1)` for this geometry and assigned target T. With a uniform policy-admissible digest, expected work per acceptance is `(h × w × k) × 2²⁵⁶ / (B + 1)`. Here it is approximately 1,048,577 work units. We checked the stock source bytes against upstream and redecoded the accepted wire records, including their header commitments, shape and assigned targets. The public results contain aggregate counts. [Official verifier](https://github.com/pearl-research-labs/pearl/blob/b0d9bab2b35956e16914b9af78681d93ae8aae68/zk-pow/src/v4/api/verify.rs) · [Official target calculation](https://github.com/pearl-research-labs/pearl/blob/b0d9bab2b35956e16914b9af78681d93ae8aae68/zk-pow/src/v4/api/proof_utils.rs)

## Where the geometry comparison stops

Sidecar's software SM86 search produces a B200-policy ticket. A private search attempt in these runs covers one 16×16 lottery tile. The official vLLM miner selects from committed hardware tiles before crediting a dense launch. Its pinned Hopper and Blackwell geometry functions both refuse a 16-column launch. As a positive control, the same functions assigned 8,388,608 work units to a mineable 64×128×1024 shape on both profiles. The official miner documents SM90, SM100 and SM120 support. Its work formula agrees arithmetically for complete tilings, but Sidecar's private profile and the official production launch have different eligibility rules. These runs establish neither an official-vLLM RTX 3080 rate nor performance on current-PRL mainnet. [Official geometry implementation](https://github.com/pearl-research-labs/pearl/blob/c813f7f263021a7e99354a25977c7f2a9e3e1d7a/miner/vllm-miner/src/vllm_miner/mining_config.py) · [Official miner capabilities](https://github.com/pearl-research-labs/pearl/blob/c813f7f263021a7e99354a25977c7f2a9e3e1d7a/miner/vllm-miner/README.md)

## Where wall time went

| Hard-cancel observation | Measured value |
|---|---:|
| Full miner interval, including warmup | 2,100.30 s |
| Proving, including canceled attempts and restart handling | 2,074.75 s (98.79%) |
| Search calls, including host overhead | 20.62 s (0.98%) |
| Submission/response | 2.83 s |
| Scored completed submission proof time, median | 38.668 s |
| Scored cgroup CPU use | 3.795 of 4 CPU equivalents |
| Peak sampled cgroup memory, scored cohort | 8.188 GiB |

The serial loop waits for the proof and submission before starting another search. On this trace, removing all search-call time could recover at most 20.62 seconds from the full interval at fixed proof workload and acceptance outcomes. The time-weighted impact of a faster kernel on the accepted rate is therefore limited until work overlaps or prover capacity increases. Search-only throughput needs its own sustained, fixed-work denominator. The 196 scored tickets spent just 17.43 seconds inside search calls and 1.61 seconds inside the worker's successful native search timer. Neither interval represents continuous GPU operation, and the native timer includes more than kernel execution.

At this private target an eligible ticket wins with probability about one in four. An uncapped producer can fill a queue much faster than a four-thread prover can drain it. A useful pipeline bounds its witness queue, associates each witness with its authenticated generation and target, and retires stale work before expensive proof dispatch. A second four-thread worker needs independent CPU and memory capacity. The current pool sends its configured target at authorization. A miner's unilateral target change cannot increase the weight of the peer's receipts.

The reproducible audit takes the sealed arm directory and the exact upstream `mining_config.py`. It executes the upstream pure geometry definitions and reads the closed peer snapshots without sending work.

```sh
python3 tools/fp8_accounting/audit_geometry.py ARM_DIR PINNED_MINING_CONFIG_PY
```

## Sustained RTX 3080 search capacity

The 300-second fixed-job RegressionNet experiment kept the GPU search worker supplied with batches of 64. It completed 13 segments and 106,496 attempts in 300.064 seconds, or **354.91 completed search attempts/s**. Wall time includes process launches, transfers, host processing and reaping. The final interrupted segment received zero credit. The worker reported 1,625 local target hits. The independent stock plain-witness check accepted the first retained winner from each of the 13 completed segments and refused each wrong-parent control. Pool submissions and recursive proofs in the search window were both zero. The worker did not emit the per-attempt eligibility census needed for a protocol hashrate.

On the selected board, trapezoidal integration over the complete interval gave 92.42 W average and a sampled peak temperature of 63 °C. The longest telemetry gap was 1.142 s. The completed segments recorded 5.285 s of CUDA kernel events, 3.525 s of host-to-device events and 41.654 s of device-to-host events. These device-side sums cover the traced calls and are not end-to-end time. A transfer-oriented change should report completed attempts over the full wall and independently validate winners.

The controlled private Testnet2 B arm subsequently delivered 26,652.70 eligible work units/s and 20,169.63 target-weighted accepted work units/s with 35 independently credited shares. Its sole grace reuse did not improve either primary metric over hard cancellation. [Measured A/B results](https://github.com/Zombiekilla25/project-sidecar/issues/12#issuecomment-7463244427)

## CPU proof capacity on the same witness

The strict two-thread run finished the cold proof in **90.08 s** and the resident proof in **74.48 s**. The retained matched four-thread values were **47.82 s** and **39.15 s**. Each arm used the same stock module, witness and verifier. The two new certificates passed independent share-target verification; each failed the stricter block target and a corrupted-proof check. No submissions were made. The two-thread cgroup peaked at 7.95 GiB and 67 °C CPU. Two observed producer peaks sum to 15.87 GiB before reserving memory for the rest of the service. The existing 14 GiB limit therefore rules out a simultaneous two-worker test on this host. Lowering thread count slowed proof generation and did not make the proposed pair fit. A second independent proof host or a demonstrated reduction in prover memory is required for that comparison.

The search and proof evidence manifest is `aca006a61a0d6b447282fac6613912a05f325bebb7ded0fb2f516b2c3a02dba7`. The reviewed [bounded candidate queue](https://github.com/Zombiekilla25/project-sidecar/pull/71) has deterministic fixture coverage. Independent credited work remains the measurement for a hardware pipeline with simultaneous search and proof.
