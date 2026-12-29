# Coin tracker

Updated 2026-12-29 02:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19535 (each once, at first sight)
- Scam filter: 13378 pass, 6157 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5087 | 5085 | -18% | -10% | 5049 | -31% | -35% | 4952 | -35% | -52% | 22% of 5085 | +18859% |
| soltracker | 13531 | 13500 | -19% | -51% | 13381 | -33% | -60% | 13000 | -36% | -64% | 16% of 13507 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19535 | 19498 | -18% | -44% | 19347 | -32% | -58% | 18877 | -35% | -63% | 18% of 19509 | +4995% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6157 | 6145 | -14% | -40% | 6096 | -40% | -61% | 5913 | -42% | -65% | 23% of 6149 | +15042% |
| pass | 13378 | 13353 | -20% | -44% | 13251 | -28% | -56% | 12964 | -32% | -61% | 16% of 13360 | +372% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15125 | 15093 | -20% | -51% | 14965 | -34% | -61% | 14559 | -38% | -65% | 17% of 15101 | +100% |
| yes | 4410 | 4405 | -11% | -2% | 4382 | -24% | -10% | 4318 | -28% | -19% | 24% of 4408 | +21715% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14422 | 14387 | -18% | -49% | 14272 | -32% | -59% | 13899 | -35% | -63% | 17% of 14398 | +101% |
| yes | 5087 | 5085 | -18% | -10% | 5049 | -31% | -35% | 4952 | -35% | -52% | 22% of 5085 | +18859% |
