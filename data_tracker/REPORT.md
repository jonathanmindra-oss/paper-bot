# Coin tracker

Updated 2026-12-29 20:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19981 (each once, at first sight)
- Scam filter: 13643 pass, 6338 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5180 | 5170 | -18% | -10% | 5138 | -31% | -37% | 5049 | -35% | -54% | 22% of 5170 | +18534% |
| soltracker | 13888 | 13856 | -19% | -51% | 13712 | -33% | -60% | 13382 | -36% | -64% | 16% of 13863 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19981 | 19936 | -18% | -44% | 19763 | -32% | -58% | 19348 | -35% | -63% | 18% of 19947 | +4891% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6338 | 6319 | -14% | -40% | 6242 | -40% | -61% | 6097 | -43% | -65% | 23% of 6323 | +14692% |
| pass | 13643 | 13617 | -20% | -44% | 13521 | -28% | -56% | 13251 | -32% | -61% | 16% of 13624 | +366% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15500 | 15464 | -20% | -51% | 15318 | -34% | -61% | 14966 | -38% | -65% | 17% of 15472 | +100% |
| yes | 4481 | 4472 | -11% | -2% | 4445 | -24% | -11% | 4382 | -27% | -20% | 24% of 4475 | +21408% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14775 | 14740 | -18% | -49% | 14599 | -32% | -59% | 14273 | -36% | -63% | 17% of 14751 | +100% |
| yes | 5180 | 5170 | -18% | -10% | 5138 | -31% | -37% | 5049 | -35% | -54% | 22% of 5170 | +18534% |
