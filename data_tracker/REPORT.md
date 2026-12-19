# Coin tracker

Updated 2026-12-19 08:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13566 (each once, at first sight)
- Scam filter: 9615 pass, 3951 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3933 | 3933 | -15% | -3% | 3909 | -27% | -15% | 3828 | -32% | -27% | 19% of 3933 | +23365% |
| soltracker | 8638 | 8617 | -19% | -51% | 8583 | -31% | -60% | 8184 | -36% | -65% | 16% of 8624 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13566 | 13541 | -17% | -38% | 13483 | -29% | -56% | 13009 | -35% | -61% | 18% of 13552 | +6845% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3951 | 3938 | -12% | -29% | 3919 | -39% | -60% | 3753 | -42% | -65% | 23% of 3942 | +23334% |
| pass | 9615 | 9603 | -19% | -40% | 9564 | -25% | -55% | 9256 | -32% | -60% | 16% of 9610 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9924 | 9902 | -20% | -51% | 9860 | -32% | -61% | 9438 | -38% | -65% | 17% of 9910 | +102% |
| yes | 3642 | 3639 | -9% | -1% | 3623 | -22% | -6% | 3571 | -27% | -13% | 22% of 3642 | +25201% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9607 | 9582 | -18% | -48% | 9548 | -30% | -59% | 9155 | -36% | -63% | 18% of 9593 | +102% |
| yes | 3933 | 3933 | -15% | -3% | 3909 | -27% | -15% | 3828 | -32% | -27% | 19% of 3933 | +23365% |
