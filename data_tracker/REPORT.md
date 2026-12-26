# Coin tracker

Updated 2026-12-26 12:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17932 (each once, at first sight)
- Scam filter: 12366 pass, 5566 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4768 | 4764 | -17% | -7% | 4750 | -30% | -30% | 4647 | -34% | -44% | 22% of 4764 | +19245% |
| soltracker | 12218 | 12190 | -18% | -51% | 12096 | -32% | -60% | 11742 | -35% | -64% | 16% of 12197 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17932 | 17897 | -17% | -43% | 17791 | -31% | -57% | 17341 | -34% | -62% | 18% of 17908 | +5213% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5566 | 5554 | -13% | -38% | 5518 | -39% | -61% | 5351 | -40% | -65% | 23% of 5558 | +16608% |
| pass | 12366 | 12343 | -19% | -44% | 12273 | -27% | -56% | 11990 | -31% | -61% | 16% of 12350 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13725 | 13695 | -20% | -51% | 13599 | -33% | -61% | 13221 | -36% | -65% | 17% of 13703 | +103% |
| yes | 4207 | 4202 | -10% | -2% | 4192 | -23% | -9% | 4120 | -27% | -18% | 23% of 4205 | +21793% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13138 | 13107 | -17% | -49% | 13015 | -31% | -59% | 12668 | -34% | -63% | 17% of 13118 | +103% |
| yes | 4768 | 4764 | -17% | -7% | 4750 | -30% | -30% | 4647 | -34% | -44% | 22% of 4764 | +19245% |
