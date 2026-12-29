# Coin tracker

Updated 2026-12-29 19:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19980 (each once, at first sight)
- Scam filter: 13642 pass, 6338 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5179 | 5167 | -18% | -10% | 5136 | -31% | -37% | 5046 | -35% | -54% | 22% of 5167 | +18541% |
| soltracker | 13888 | 13856 | -19% | -51% | 13712 | -33% | -60% | 13382 | -36% | -64% | 16% of 13863 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19980 | 19933 | -18% | -44% | 19761 | -32% | -58% | 19345 | -35% | -63% | 18% of 19944 | +4892% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6338 | 6317 | -14% | -40% | 6242 | -40% | -61% | 6096 | -43% | -65% | 23% of 6321 | +14692% |
| pass | 13642 | 13616 | -20% | -44% | 13519 | -28% | -56% | 13249 | -32% | -61% | 16% of 13623 | +366% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15499 | 15464 | -20% | -51% | 15316 | -34% | -61% | 14964 | -38% | -65% | 17% of 15472 | +100% |
| yes | 4481 | 4469 | -11% | -2% | 4445 | -24% | -11% | 4381 | -27% | -20% | 24% of 4472 | +21408% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14775 | 14740 | -18% | -49% | 14599 | -32% | -59% | 14273 | -36% | -63% | 17% of 14751 | +100% |
| yes | 5179 | 5167 | -18% | -10% | 5136 | -31% | -37% | 5046 | -35% | -54% | 22% of 5167 | +18541% |
