# Zecnero CPU live canary

On December 12, 2026, Project Sidecar completed an attended, bounded Zecnero mainnet CPU mining canary with `rx/zecnero2`.

| Observation | Result |
|---|---:|
| CPU mining threads | 2 |
| Miner-reported 10-second rate | 830.9 H/s |
| Pool jobs received | 5 |
| Shares acknowledged by the pool protocol | 1 accepted, 0 rejected |
| Time to first job | 0.515 s |
| Time to dataset readiness | 12.236 s |
| Peak sampled CPU temperature | 63 °C |

The miner logged the full session and the run released its resources cleanly. Sidecar's CPU developer fee and the miner donation were both 0%. A later read-only pool record corroborated activity for the same worker within the canary window. Payout credit remains unverified. The rate is a short live measurement on the tested host. Continuous operation and longer performance comparisons remain separate qualification steps.
