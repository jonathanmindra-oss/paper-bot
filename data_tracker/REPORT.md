# Coin tracker

Updated 2026-12-15 11:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11209 (each once, at first sight)
- Scam filter: 8083 pass, 3126 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3469 | 3467 | -15% | -2% | 3444 | -25% | -10% | 3342 | -29% | -18% | 18% of 3467 | +26509% |
| soltracker | 6721 | 6701 | -19% | -51% | 6625 | -32% | -61% | 6241 | -36% | -65% | 16% of 6705 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11209 | 11183 | -17% | -33% | 11085 | -29% | -54% | 10600 | -33% | -60% | 18% of 11191 | +8303% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3126 | 3117 | -11% | -17% | 3081 | -37% | -57% | 2909 | -39% | -63% | 23% of 3118 | +29658% |
| pass | 8083 | 8066 | -19% | -37% | 8004 | -25% | -54% | 7691 | -31% | -59% | 16% of 8073 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7889 | 7868 | -20% | -51% | 7784 | -32% | -61% | 7380 | -37% | -65% | 17% of 7873 | +100% |
| yes | 3320 | 3315 | -8% | -1% | 3301 | -20% | -5% | 3220 | -24% | -11% | 21% of 3318 | +27652% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7714 | 7690 | -17% | -46% | 7615 | -31% | -58% | 7232 | -35% | -63% | 19% of 7698 | +100% |
| yes | 3469 | 3467 | -15% | -2% | 3444 | -25% | -10% | 3342 | -29% | -18% | 18% of 3467 | +26509% |
