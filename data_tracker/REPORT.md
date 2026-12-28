# Coin tracker

Updated 2026-12-28 20:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19390 (each once, at first sight)
- Scam filter: 13277 pass, 6113 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5057 | 5046 | -18% | -9% | 5002 | -31% | -34% | 4931 | -35% | -51% | 22% of 5046 | +18279% |
| soltracker | 13414 | 13379 | -19% | -51% | 13238 | -33% | -60% | 12900 | -36% | -64% | 16% of 13386 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19390 | 19342 | -18% | -43% | 19162 | -32% | -58% | 18758 | -35% | -63% | 18% of 19353 | +4845% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6113 | 6095 | -14% | -40% | 6017 | -40% | -61% | 5868 | -42% | -65% | 23% of 6099 | +15237% |
| pass | 13277 | 13247 | -20% | -44% | 13145 | -28% | -56% | 12890 | -32% | -61% | 16% of 13254 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15001 | 14961 | -20% | -51% | 14808 | -34% | -61% | 14457 | -37% | -65% | 17% of 14969 | +100% |
| yes | 4389 | 4381 | -11% | -2% | 4354 | -24% | -10% | 4301 | -28% | -19% | 24% of 4384 | +20985% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14307 | 14270 | -18% | -49% | 14134 | -32% | -59% | 13801 | -35% | -63% | 17% of 14281 | +100% |
| yes | 5057 | 5046 | -18% | -9% | 5002 | -31% | -34% | 4931 | -35% | -51% | 22% of 5046 | +18279% |
