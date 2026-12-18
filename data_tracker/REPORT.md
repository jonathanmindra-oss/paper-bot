# Coin tracker

Updated 2026-12-18 12:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13101 (each once, at first sight)
- Scam filter: 9320 pass, 3781 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3840 | 3838 | -16% | -3% | 3819 | -27% | -15% | 3709 | -31% | -24% | 19% of 3838 | +23913% |
| soltracker | 8261 | 8237 | -19% | -51% | 8140 | -30% | -61% | 7739 | -36% | -65% | 16% of 8244 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13101 | 13071 | -17% | -38% | 12958 | -29% | -56% | 12450 | -34% | -61% | 18% of 13082 | +7118% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3781 | 3769 | -12% | -29% | 3732 | -39% | -60% | 3584 | -41% | -65% | 23% of 3773 | +24498% |
| pass | 9320 | 9302 | -19% | -40% | 9226 | -25% | -55% | 8866 | -31% | -60% | 16% of 9309 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9521 | 9495 | -20% | -51% | 9393 | -32% | -61% | 8967 | -37% | -65% | 17% of 9503 | +102% |
| yes | 3580 | 3576 | -9% | -1% | 3565 | -22% | -6% | 3483 | -26% | -12% | 22% of 3579 | +25609% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9235 | 9207 | -18% | -48% | 9113 | -30% | -59% | 8715 | -36% | -63% | 18% of 9218 | +102% |
| yes | 3840 | 3838 | -16% | -3% | 3819 | -27% | -15% | 3709 | -31% | -24% | 19% of 3838 | +23913% |
