# Coin tracker

Updated 2026-12-24 18:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16934 (each once, at first sight)
- Scam filter: 11741 pass, 5193 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4571 | 4567 | -17% | -6% | 4537 | -29% | -26% | 4441 | -33% | -41% | 21% of 4567 | +20145% |
| soltracker | 11406 | 11375 | -18% | -51% | 11267 | -31% | -60% | 10873 | -33% | -64% | 16% of 11382 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16934 | 16895 | -17% | -42% | 16758 | -30% | -57% | 16273 | -33% | -62% | 18% of 16906 | +5529% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5193 | 5178 | -13% | -38% | 5121 | -38% | -60% | 4925 | -39% | -65% | 23% of 5182 | +17887% |
| pass | 11741 | 11717 | -19% | -43% | 11637 | -26% | -56% | 11348 | -30% | -61% | 16% of 11724 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12865 | 12830 | -19% | -51% | 12715 | -32% | -61% | 12295 | -35% | -65% | 17% of 12838 | +105% |
| yes | 4069 | 4065 | -10% | -2% | 4043 | -23% | -8% | 3978 | -26% | -17% | 23% of 4068 | +22592% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12337 | 12302 | -17% | -49% | 12195 | -30% | -59% | 11806 | -33% | -63% | 17% of 12313 | +105% |
| yes | 4571 | 4567 | -17% | -6% | 4537 | -29% | -26% | 4441 | -33% | -41% | 21% of 4567 | +20145% |
