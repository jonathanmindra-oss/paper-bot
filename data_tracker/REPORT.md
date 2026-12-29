# Coin tracker

Updated 2026-12-29 07:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19640 (each once, at first sight)
- Scam filter: 13438 pass, 6202 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5109 | 5106 | -18% | -10% | 5086 | -31% | -37% | 4978 | -34% | -52% | 22% of 5106 | +18722% |
| soltracker | 13614 | 13593 | -19% | -51% | 13502 | -33% | -60% | 13092 | -36% | -64% | 16% of 13600 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19640 | 19612 | -18% | -44% | 19501 | -32% | -58% | 18993 | -35% | -63% | 18% of 19623 | +4956% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6202 | 6190 | -14% | -40% | 6145 | -40% | -61% | 5957 | -42% | -65% | 23% of 6194 | +14923% |
| pass | 13438 | 13422 | -20% | -44% | 13356 | -28% | -56% | 13036 | -32% | -62% | 16% of 13429 | +369% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15210 | 15188 | -20% | -51% | 15095 | -34% | -61% | 14654 | -38% | -65% | 17% of 15196 | +100% |
| yes | 4430 | 4424 | -11% | -2% | 4406 | -24% | -11% | 4339 | -27% | -20% | 24% of 4427 | +21597% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14505 | 14480 | -18% | -49% | 14389 | -32% | -59% | 13989 | -36% | -63% | 17% of 14491 | +100% |
| yes | 5109 | 5106 | -18% | -10% | 5086 | -31% | -37% | 4978 | -34% | -52% | 22% of 5106 | +18722% |
