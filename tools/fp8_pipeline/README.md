# Single-prover GPU lookahead

This experimental adapter lets the existing GPU searcher work on the next candidate while the current candidate goes through the stock verifier, four-thread prover and sender. A session can hold one candidate with at most 128 KiB of witness data. A search that finds a witness stops until the miner takes or discards it. A run of misses yields between batches and stops after 64 batches.

Candidates carry the session, job generation, header and target they were searched against. The adapter checks those fields again when consuming a buffered candidate. The stock miner independently verifies the opening and the certificate, handles hard cancellation, checks for duplicate submissions and records the peer's response. The extension never submits from the background search.

Run the focused suite from this directory:

```sh
python3 -B -m unittest -v test_pipeline
```

The fixtures cover search/proof overlap, bounded buffering, miss handling, retirement, connection or target changes, cancellation and errors. They do not measure mining performance. A private Testnet2 comparison uses one stock prover in both arms, with independent receipt accounting and the same device, limits and geometry. The primary result is credited work per elapsed second, alongside eligible work, observed overlap, power and proof latency. Current-PRL miner-reported TH/s uses a separate protocol and backend.

The published Linux installer and its default mining behavior remain unchanged.
