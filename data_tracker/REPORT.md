# Coin tracker

Updated 2026-12-29 01:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19511 (each once, at first sight)
- Scam filter: 13362 pass, 6149 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5087 | 5079 | -18% | -10% | 5043 | -31% | -35% | 4951 | -35% | -52% | 22% of 5079 | +18881% |
| soltracker | 13507 | 13482 | -19% | -51% | 13362 | -33% | -60% | 12989 | -36% | -64% | 16% of 13489 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19511 | 19474 | -18% | -44% | 19322 | -32% | -58% | 18865 | -35% | -63% | 18% of 19485 | +5001% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6149 | 6138 | -14% | -40% | 6088 | -40% | -61% | 5910 | -42% | -65% | 23% of 6142 | +15062% |
| pass | 13362 | 13336 | -20% | -44% | 13234 | -28% | -56% | 12955 | -32% | -61% | 16% of 13343 | +372% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15101 | 15073 | -20% | -51% | 14944 | -34% | -61% | 14548 | -38% | -65% | 17% of 15081 | +100% |
| yes | 4410 | 4401 | -11% | -2% | 4378 | -24% | -10% | 4317 | -28% | -19% | 24% of 4404 | +21734% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14398 | 14369 | -18% | -49% | 14253 | -32% | -59% | 13888 | -35% | -63% | 17% of 14380 | +101% |
| yes | 5087 | 5079 | -18% | -10% | 5043 | -31% | -35% | 4951 | -35% | -52% | 22% of 5079 | +18881% |
