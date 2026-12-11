# Coin tracker

Updated 2026-12-11 22:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9170 (each once, at first sight)
- Scam filter: 6761 pass, 2409 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3068 | 3054 | -14% | -2% | 3026 | -22% | -7% | 2911 | -26% | -13% | 16% of 3054 | +30160% |
| soltracker | 5067 | 5039 | -17% | -49% | 4933 | -29% | -60% | 4630 | -33% | -64% | 15% of 5042 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9170 | 9125 | -15% | -25% | 8993 | -26% | -51% | 8583 | -31% | -57% | 18% of 9132 | +10212% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2409 | 2401 | -7% | -6% | 2368 | -34% | -49% | 2268 | -35% | -57% | 23% of 2402 | +38553% |
| pass | 6761 | 6724 | -17% | -32% | 6625 | -24% | -51% | 6315 | -29% | -57% | 16% of 6730 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6148 | 6119 | -18% | -49% | 6005 | -30% | -60% | 5669 | -35% | -65% | 17% of 6123 | +101% |
| yes | 3022 | 3006 | -8% | -1% | 2988 | -18% | -4% | 2914 | -23% | -9% | 20% of 3009 | +30539% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6076 | 6045 | -15% | -42% | 5941 | -28% | -57% | 5646 | -33% | -62% | 19% of 6052 | +100% |
| yes | 3068 | 3054 | -14% | -2% | 3026 | -22% | -7% | 2911 | -26% | -13% | 16% of 3054 | +30160% |
