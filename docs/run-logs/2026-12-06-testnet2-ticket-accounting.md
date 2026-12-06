# Counting native Pearl V4 work on the RTX 3080

The measurement starts with a completed lottery ticket. For the native worker used here, one attempt constructs a fresh pair of committed operands, each with 16 rows and 1,024 elements per row. The result has exactly one 16 × 16 lottery tile. The hash of its folded accumulator is tested against the job target. The physical GPU is an RTX 3080 (SM86). The proof commits to B200 arithmetic, FP8 E4M3 prequantization and rank 32.

The release-pair LUT search executable has SHA-256 `44f8b7dd35435a644f2a139168a26be42a534e0a6783149072d5f76ae0c2ffde`. Its build input is under `source-build/offline-benchmark/inputs/pool-source`. In that tree, `candidate/authentic-job-adapter/src/main.rs` adds the batch's returned attempt count only after `mine_counted_batch` succeeds. Inside `upstream/pearl-f73/zk-pow/src/v4/api/mine.rs`, the loop index advances before the computations. The index alone cannot establish completed work. Recomputing a hit during verification earns no additional ticket.

## Credited work and accepted shares

This measurement counts a unique tile only if its completed native receipt proves that the tile passed jackpot policy. Each such tile contributes **262,144 work units** under the V4 verifier's tile weighting. A target miss that reached the final difficulty comparison qualifies. A policy failure contributes zero. The live meter uses the existing native audit mode, batches of at most eight and per-attempt rejection reasons. It validates the seed and ordinal sequence against the batch, the number of calls into the official verifier and the native outcome. It commits the whole receipt atomically and refuses duplicate header/seed/ordinal identities. Failed, partial or canceled batches contribute zero. Audit mode runs the stock verifier on misses and can affect throughput.

Full-wall effective H/s divides these work units by elapsed seconds, including proof generation, network waits, stale work and final drain. The search-only denominator is time inside the host search calls, including child startup and handoff. Neither rate uses a count of CUDA instructions. The underlying compact target decoder and the inclusive difficulty comparison are in the [upstream V4 verifier](https://github.com/pearl-research-labs/pearl/blob/adbfbbac351311859f7f662060f40ef6e57fe109/zk-pow/src/v4/api/proof_utils.rs).

The private pool provides a second, statistical measure. For each independently accepted share, decode its own compact target to the positive 256-bit integer T. With tile work W, the inclusive digest bound is B = min(T × W, 2²⁵⁶ − 1). For a uniform digest conditional on policy eligibility, the expected credited work per acceptance is W × 2²⁵⁶ / (B + 1). Sum that value across distinct durable receipts matched to the miner's submissions, then divide by the same full-wall time. The estimate varies with share luck. Server receipt, wire digest, header, job, committed geometry and actual assigned target must agree.

## What the earlier offline result establishes

The pinned parser decoded all 37 retained winning witnesses from the resident-prover RegressionNet run. The 8,000 distinct completed attempts comprised 117 verified policy-and-target passes and 7,883 cheap-screen target misses. The cheap screen did not record jackpot-policy admissibility for those misses. Over 1,827.476 seconds, the receipts establish **1,147,568 logical tile products/s** across attempted tiles and a **16,783 work units/s lower bound** from the verified eligible tiles. Exact eligible-ticket H/s for this historical run is unavailable. No work was submitted to a pool.

## Live scored interval

Warmup was five minutes. The miner admitted scored search calls from 2026-12-06T16:47:01.963368+00:00 to 2026-12-06T17:17:01.963368+00:00, then drained through 2026-12-06T17:17:17.450993+00:00. The cohort follows search start time through proof and submission so a warmup winner cannot earn scored acceptance. Of 146 completed attempts, 146 passed the policy, including 50 local target winners. 37 resulting certificates matched fresh private-pool receipts. 12 distinct jobs had completed search. Share target bits were 0x1e0fffff. Accepted, rejected and unknown submission acknowledgments in the scored cohort were 37, 2 and 0.

The fixed 30-minute interval contains 38 acceptances by acknowledgment time, including one warmup winner. The scored search cohort contains 37 acceptances. Across warmup and scoring together, the pool added 43 independently matched accepts and classified both rejected submissions as stale. The remaining 11 scored local winners retired during proof generation.

The device telemetry covered 1815.488 seconds with a maximum sample gap of 1.193 seconds. Peak CPU package temperature was 72 °C. These power samples measure the GPU board. The [performance table](../benchmarks.md) gives both wall-time denominators and the independently reconciled pool estimate.

Terminal evidence manifest SHA-256: `8684c50aeb6245b33407a8038330204bed3e1c8b82fa44a3dbd5b3a4fddc0586`.
