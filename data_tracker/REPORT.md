# Coin tracker

Updated 2026-12-11 16:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9000 (each once, at first sight)
- Scam filter: 6631 pass, 2369 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3027 | 3023 | -14% | -2% | 3001 | -22% | -7% | 2856 | -25% | -12% | 16% of 3023 | +30410% |
| soltracker | 4935 | 4924 | -16% | -49% | 4840 | -29% | -60% | 4469 | -33% | -64% | 15% of 4927 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9000 | 8981 | -15% | -25% | 8875 | -26% | -51% | 8372 | -30% | -57% | 18% of 8988 | +10346% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2369 | 2366 | -7% | -6% | 2338 | -34% | -47% | 2219 | -34% | -57% | 22% of 2367 | +39045% |
| pass | 6631 | 6615 | -17% | -32% | 6537 | -23% | -51% | 6153 | -29% | -57% | 16% of 6621 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6009 | 5996 | -18% | -49% | 5903 | -30% | -60% | 5495 | -34% | -64% | 17% of 6000 | +101% |
| yes | 2991 | 2985 | -8% | -1% | 2972 | -18% | -4% | 2877 | -22% | -9% | 20% of 2988 | +30703% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5947 | 5932 | -15% | -42% | 5848 | -28% | -57% | 5490 | -33% | -62% | 19% of 5939 | +100% |
| yes | 3027 | 3023 | -14% | -2% | 3001 | -22% | -7% | 2856 | -25% | -12% | 16% of 3023 | +30410% |
