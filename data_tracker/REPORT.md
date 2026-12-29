# Coin tracker

Updated 2026-12-29 01:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19510 (each once, at first sight)
- Scam filter: 13361 pass, 6149 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5086 | 5077 | -18% | -10% | 5042 | -31% | -35% | 4950 | -35% | -52% | 22% of 5077 | +18885% |
| soltracker | 13507 | 13482 | -19% | -51% | 13354 | -33% | -60% | 12982 | -36% | -64% | 16% of 13489 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19510 | 19472 | -18% | -44% | 19314 | -32% | -58% | 18857 | -35% | -63% | 18% of 19483 | +5003% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6149 | 6138 | -14% | -40% | 6084 | -40% | -61% | 5907 | -42% | -65% | 23% of 6142 | +15071% |
| pass | 13361 | 13334 | -20% | -44% | 13230 | -28% | -56% | 12950 | -32% | -62% | 16% of 13341 | +372% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15101 | 15073 | -20% | -51% | 14936 | -34% | -61% | 14541 | -38% | -65% | 17% of 15081 | +100% |
| yes | 4409 | 4399 | -11% | -2% | 4378 | -24% | -10% | 4316 | -28% | -19% | 24% of 4402 | +21734% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14398 | 14369 | -18% | -49% | 14246 | -32% | -59% | 13881 | -35% | -63% | 17% of 14380 | +101% |
| yes | 5086 | 5077 | -18% | -10% | 5042 | -31% | -35% | 4950 | -35% | -52% | 22% of 5077 | +18885% |
