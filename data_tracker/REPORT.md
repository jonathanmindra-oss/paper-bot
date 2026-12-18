# Coin tracker

Updated 2026-12-18 09:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13057 (each once, at first sight)
- Scam filter: 9289 pass, 3768 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3832 | 3831 | -16% | -3% | 3810 | -27% | -14% | 3704 | -31% | -24% | 19% of 3831 | +23969% |
| soltracker | 8224 | 8197 | -19% | -51% | 8103 | -30% | -61% | 7700 | -36% | -65% | 16% of 8204 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13057 | 13025 | -17% | -38% | 12912 | -29% | -56% | 12406 | -34% | -61% | 18% of 13036 | +7143% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3768 | 3758 | -12% | -29% | 3717 | -39% | -60% | 3565 | -41% | -65% | 23% of 3762 | +24597% |
| pass | 9289 | 9267 | -19% | -40% | 9195 | -25% | -55% | 8841 | -31% | -60% | 16% of 9274 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9481 | 9453 | -20% | -51% | 9352 | -32% | -61% | 8927 | -37% | -65% | 17% of 9461 | +102% |
| yes | 3576 | 3572 | -9% | -1% | 3560 | -22% | -6% | 3479 | -26% | -12% | 22% of 3575 | +25645% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9199 | 9168 | -18% | -48% | 9076 | -30% | -59% | 8676 | -36% | -63% | 18% of 9179 | +102% |
| yes | 3832 | 3831 | -16% | -3% | 3810 | -27% | -14% | 3704 | -31% | -24% | 19% of 3831 | +23969% |
