# Coin tracker

Updated 2026-12-11 22:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9167 (each once, at first sight)
- Scam filter: 6758 pass, 2409 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3065 | 3054 | -14% | -2% | 3024 | -22% | -7% | 2909 | -26% | -13% | 16% of 3054 | +30180% |
| soltracker | 5067 | 5039 | -17% | -49% | 4933 | -29% | -60% | 4617 | -33% | -64% | 15% of 5042 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9167 | 9125 | -15% | -25% | 8991 | -26% | -51% | 8569 | -31% | -57% | 18% of 9132 | +10214% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2409 | 2401 | -7% | -6% | 2368 | -34% | -49% | 2263 | -35% | -57% | 23% of 2402 | +38553% |
| pass | 6758 | 6724 | -17% | -32% | 6623 | -24% | -51% | 6306 | -29% | -57% | 16% of 6730 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6148 | 6119 | -18% | -49% | 6005 | -30% | -60% | 5656 | -35% | -65% | 17% of 6123 | +101% |
| yes | 3019 | 3006 | -8% | -1% | 2986 | -18% | -4% | 2913 | -23% | -9% | 20% of 3009 | +30560% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6076 | 6045 | -15% | -42% | 5941 | -28% | -57% | 5634 | -33% | -62% | 19% of 6052 | +100% |
| yes | 3065 | 3054 | -14% | -2% | 3024 | -22% | -7% | 2909 | -26% | -13% | 16% of 3054 | +30180% |
