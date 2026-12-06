# Octominer current-PRL baselines and private Testnet2 canaries

Each measurement used one selected card on Ubuntu 22.04.5. The current-PRL runs used official SRBMiner-MULTI 3.9.3, five minutes of warm-up and a 30-minute scoring window. The rates below are miner-reported, time-weighted readings. Watts are sampled board draw. The pool returned no independent worker rate or share counters for these windows.

| Card | Existing cap | Miner TH/s | Rate coverage | Mean board W | Peak °C | Backend accepts |
|---|---:|---:|---:|---:|---:|---:|
| RTX 3060 8 GiB | 170 W | 54.44 | 98.92% | 145.84 | 61 | 9 |
| RTX 3060 12 GiB | 170 W | 55.23 | 96.70% | 156.25 | 72 | 7 |
| RTX 3060 Ti | 200 W | 72.52 | 98.92% | 183.69 | 70 | 20 |
| RTX 3070 | 220 W | 66.75 | 98.36% | 80.17 | 52 | 13 |

Rejected and stale counts were unavailable on these four runs. The 3.9.0 RTX 3060 12 GiB and RTX 3070 watchdog stops remain separate partial results. The previously measured Ubuntu 24.04 desktop RTX 3080 delivered 109.00 TH/s at 209.66 W mean board draw. Its result applies to that desktop card. The 320 W Octominer RTX 3080 still lacks confirmation of its sustained slot, riser and auxiliary-power envelope.

## Native FP8 on private Testnet2

Each Jammy GPU searched one authenticated job. A separate Ubuntu 24.04 host ran the four-thread stock prover and the sole sender. Every opening passed the stock plain verifier. Peer credit requires an exact wire joined to a new entry in the primary ledger. The full wall below starts with the client and ends after transport and proof drain.

| Jammy search card | Completed native attempts | Search and return (s) | Full wall (s) | Local proof retirements | Peer accepts | Peer-credited expected work/s over this canary |
|---|---:|---:|---:|---:|---:|---:|
| RTX 3060 12 GiB | 1 | 2.270 | 25.540 | 1 | 0 | 0.00 |
| RTX 3060 8 GiB | 1 | 2.119 | 12.842 | 1 | 0 | 0.00 |
| RTX 3060 Ti | 1 | 2.320 | 49.908 | 0 | 1 | 21,010.00 |

Each search found one opening. The two RTX 3060 jobs retired during proof. The RTX 3060 Ti produced one independently credited certificate worth 1,048,577.00 expected work units. All three had zero unresolved sends. Each guard retained one physical board sample, which gives no time coverage for mean power or efficiency. These single-job results cannot establish a sustained per-card Testnet2 rate.

The earlier RTX 3070 standalone measurement remains the longer native observation: 22 independently credited shares in 664.572 s full wall, or 17,356.05 expected work units/s. Current-PRL TH/s, private expected work/s, eligible work/s and fixture attempts/s have separate ledger entries.

All selected services and owned GPU contexts released, all seven boards were idle at handback, and each selected cap matched its starting value. The historical PCIe/Xid card stayed excluded.

## Evidence

- RTX 3060 12 GiB native canary manifest SHA-256 `130321f3e74b9a16b218c27124c340668ecda807b2d2f3127f1eb05c1ba1d66c`.
- RTX 3060 8 GiB native canary manifest SHA-256 `d9021f56715bd13bbe89a52462b0cf9d7aabf4f2600248a71185b8b41a8d1788`.
- RTX 3060 Ti native canary manifest SHA-256 `6b122c9b111c6751002a347460e2cb0e030b361dcf5d5ab66e5398bb37429a54`.
- RTX 3060 12 GiB 3.9.3 current-PRL manifest SHA-256 `eb1a7b7a88877d3b8b5952966ec75ca5bf1d391d295cd5e056dad8e361048783`.
- RTX 3070 3.9.3 current-PRL manifest SHA-256 `ba1e6618f8051efc7589d472f51696e2d22ef2c7b03859b2cc76b67305eb4e0a`.
