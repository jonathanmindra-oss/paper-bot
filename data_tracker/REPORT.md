# Coin tracker

Updated 2026-12-29 04:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19580 (each once, at first sight)
- Scam filter: 13409 pass, 6171 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5098 | 5095 | -18% | -10% | 5070 | -31% | -36% | 4968 | -34% | -52% | 22% of 5095 | +18781% |
| soltracker | 13565 | 13544 | -19% | -51% | 13447 | -33% | -60% | 13047 | -36% | -64% | 16% of 13551 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19580 | 19552 | -18% | -43% | 19431 | -32% | -58% | 18938 | -35% | -63% | 18% of 19563 | +4974% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6171 | 6162 | -14% | -40% | 6119 | -40% | -61% | 5936 | -42% | -65% | 23% of 6166 | +14986% |
| pass | 13409 | 13390 | -20% | -44% | 13312 | -28% | -56% | 13002 | -32% | -62% | 16% of 13397 | +370% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15160 | 15138 | -20% | -51% | 15036 | -34% | -61% | 14608 | -38% | -65% | 17% of 15146 | +100% |
| yes | 4420 | 4414 | -11% | -2% | 4395 | -24% | -10% | 4330 | -27% | -20% | 24% of 4417 | +21651% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14456 | 14431 | -18% | -49% | 14335 | -32% | -59% | 13944 | -36% | -63% | 17% of 14442 | +100% |
| yes | 5098 | 5095 | -18% | -10% | 5070 | -31% | -36% | 4968 | -34% | -52% | 22% of 5095 | +18781% |
