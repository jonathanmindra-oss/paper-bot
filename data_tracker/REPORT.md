# Coin tracker

Updated 2026-12-20 10:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14174 (each once, at first sight)
- Scam filter: 9995 pass, 4179 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4039 | 4037 | -16% | -4% | 4022 | -28% | -17% | 3941 | -32% | -28% | 20% of 4037 | +22711% |
| soltracker | 9145 | 9115 | -19% | -51% | 9042 | -30% | -60% | 8666 | -35% | -64% | 16% of 9122 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14174 | 14138 | -17% | -39% | 14050 | -29% | -56% | 13598 | -34% | -61% | 18% of 14149 | +6574% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4179 | 4164 | -12% | -30% | 4125 | -37% | -60% | 3962 | -41% | -65% | 23% of 4168 | +22178% |
| pass | 9995 | 9974 | -19% | -40% | 9925 | -26% | -55% | 9636 | -31% | -60% | 16% of 9981 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10461 | 10430 | -20% | -51% | 10356 | -32% | -61% | 9953 | -37% | -65% | 17% of 10438 | +104% |
| yes | 3713 | 3708 | -10% | -1% | 3694 | -22% | -6% | 3645 | -27% | -14% | 22% of 3711 | +24718% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10109 | 10075 | -17% | -48% | 10002 | -30% | -59% | 9631 | -35% | -63% | 18% of 10086 | +104% |
| yes | 4039 | 4037 | -16% | -4% | 4022 | -28% | -17% | 3941 | -32% | -28% | 20% of 4037 | +22711% |
