# Coin tracker

Updated 2026-12-26 13:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17940 (each once, at first sight)
- Scam filter: 12372 pass, 5568 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4770 | 4767 | -17% | -7% | 4754 | -30% | -31% | 4652 | -34% | -44% | 22% of 4767 | +19229% |
| soltracker | 12224 | 12211 | -18% | -51% | 12114 | -32% | -60% | 11763 | -35% | -64% | 16% of 12218 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17940 | 17920 | -17% | -43% | 17813 | -31% | -57% | 17367 | -34% | -62% | 18% of 17931 | +5206% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5568 | 5562 | -13% | -38% | 5524 | -39% | -61% | 5360 | -40% | -65% | 23% of 5566 | +16590% |
| pass | 12372 | 12358 | -19% | -44% | 12289 | -27% | -56% | 12007 | -31% | -61% | 16% of 12365 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13731 | 13716 | -20% | -51% | 13617 | -33% | -61% | 13244 | -36% | -65% | 17% of 13724 | +103% |
| yes | 4209 | 4204 | -10% | -2% | 4196 | -23% | -9% | 4123 | -27% | -18% | 23% of 4207 | +21772% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13144 | 13127 | -17% | -49% | 13033 | -31% | -59% | 12689 | -34% | -63% | 17% of 13138 | +103% |
| yes | 4770 | 4767 | -17% | -7% | 4754 | -30% | -31% | 4652 | -34% | -44% | 22% of 4767 | +19229% |
