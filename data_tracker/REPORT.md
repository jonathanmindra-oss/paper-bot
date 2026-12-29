# Coin tracker

Updated 2026-12-29 17:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19875 (each once, at first sight)
- Scam filter: 13582 pass, 6293 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5152 | 5145 | -18% | -10% | 5123 | -31% | -37% | 5025 | -35% | -53% | 22% of 5145 | +18588% |
| soltracker | 13808 | 13769 | -19% | -51% | 13660 | -33% | -60% | 13309 | -36% | -64% | 16% of 13776 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19875 | 19827 | -18% | -43% | 19696 | -32% | -58% | 19254 | -35% | -63% | 18% of 19838 | +4908% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6293 | 6278 | -14% | -40% | 6218 | -40% | -61% | 6067 | -43% | -65% | 23% of 6282 | +14748% |
| pass | 13582 | 13549 | -20% | -44% | 13478 | -28% | -56% | 13187 | -32% | -61% | 16% of 13556 | +367% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15414 | 15373 | -20% | -51% | 15259 | -34% | -61% | 14888 | -38% | -65% | 17% of 15381 | +100% |
| yes | 4461 | 4454 | -11% | -2% | 4437 | -24% | -11% | 4366 | -27% | -20% | 24% of 4457 | +21447% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14697 | 14656 | -18% | -49% | 14547 | -32% | -59% | 14203 | -36% | -63% | 17% of 14667 | +100% |
| yes | 5152 | 5145 | -18% | -10% | 5123 | -31% | -37% | 5025 | -35% | -53% | 22% of 5145 | +18588% |
