# Coin tracker

Updated 2026-12-28 22:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19439 (each once, at first sight)
- Scam filter: 13316 pass, 6123 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5069 | 5062 | -18% | -9% | 5020 | -31% | -34% | 4936 | -35% | -51% | 22% of 5062 | +18968% |
| soltracker | 13452 | 13419 | -19% | -51% | 13286 | -33% | -60% | 12937 | -36% | -64% | 16% of 13426 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19439 | 19396 | -18% | -43% | 19228 | -32% | -58% | 18800 | -35% | -63% | 18% of 19407 | +5025% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6123 | 6114 | -14% | -40% | 6051 | -40% | -61% | 5880 | -42% | -65% | 23% of 6118 | +15153% |
| pass | 13316 | 13282 | -20% | -44% | 13177 | -28% | -56% | 12920 | -32% | -61% | 16% of 13289 | +373% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15042 | 15007 | -20% | -51% | 14864 | -34% | -61% | 14494 | -37% | -65% | 17% of 15015 | +100% |
| yes | 4397 | 4389 | -11% | -2% | 4364 | -23% | -10% | 4306 | -28% | -19% | 24% of 4392 | +21804% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14344 | 14308 | -18% | -49% | 14182 | -32% | -59% | 13838 | -35% | -63% | 17% of 14319 | +100% |
| yes | 5069 | 5062 | -18% | -9% | 5020 | -31% | -34% | 4936 | -35% | -51% | 22% of 5062 | +18968% |
