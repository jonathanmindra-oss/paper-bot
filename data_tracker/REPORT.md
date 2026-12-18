# Coin tracker

Updated 2026-12-18 14:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13144 (each once, at first sight)
- Scam filter: 9346 pass, 3798 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3847 | 3845 | -16% | -3% | 3830 | -27% | -15% | 3719 | -31% | -24% | 19% of 3845 | +23846% |
| soltracker | 8297 | 8274 | -19% | -51% | 8199 | -30% | -61% | 7774 | -36% | -65% | 16% of 8281 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13144 | 13115 | -17% | -38% | 13026 | -29% | -56% | 12495 | -34% | -61% | 18% of 13126 | +7082% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3798 | 3786 | -12% | -29% | 3758 | -39% | -60% | 3595 | -41% | -65% | 23% of 3790 | +24329% |
| pass | 9346 | 9329 | -19% | -40% | 9268 | -25% | -55% | 8900 | -31% | -60% | 16% of 9336 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9560 | 9535 | -20% | -51% | 9454 | -32% | -61% | 9004 | -37% | -65% | 17% of 9543 | +102% |
| yes | 3584 | 3580 | -9% | -1% | 3572 | -22% | -6% | 3491 | -26% | -12% | 22% of 3583 | +25560% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9271 | 9244 | -18% | -48% | 9170 | -30% | -59% | 8750 | -36% | -63% | 18% of 9255 | +102% |
| yes | 3847 | 3845 | -16% | -3% | 3830 | -27% | -15% | 3719 | -31% | -24% | 19% of 3845 | +23846% |
