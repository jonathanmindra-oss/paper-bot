# Coin tracker

Updated 2026-12-30 17:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20470 (each once, at first sight)
- Scam filter: 13962 pass, 6508 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5291 | 5283 | -18% | -11% | 5256 | -31% | -40% | 5154 | -35% | -56% | 23% of 5283 | +18120% |
| soltracker | 14270 | 14249 | -20% | -51% | 14167 | -34% | -60% | 13804 | -37% | -64% | 16% of 14256 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20470 | 20437 | -19% | -44% | 20329 | -32% | -58% | 19869 | -36% | -63% | 18% of 20448 | +4757% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6508 | 6496 | -15% | -40% | 6458 | -40% | -61% | 6290 | -43% | -65% | 23% of 6500 | +14203% |
| pass | 13962 | 13941 | -20% | -44% | 13871 | -29% | -56% | 13579 | -32% | -61% | 16% of 13948 | +358% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15914 | 15889 | -21% | -51% | 15797 | -35% | -61% | 15410 | -38% | -65% | 17% of 15897 | +99% |
| yes | 4556 | 4548 | -11% | -2% | 4532 | -24% | -12% | 4459 | -27% | -21% | 24% of 4551 | +20999% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15153 | 15128 | -19% | -49% | 15047 | -33% | -59% | 14689 | -36% | -63% | 17% of 15139 | +99% |
| yes | 5291 | 5283 | -18% | -11% | 5256 | -31% | -40% | 5154 | -35% | -56% | 23% of 5283 | +18120% |
