# Coin tracker

Updated 2026-12-10 01:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8024 (each once, at first sight)
- Scam filter: 5884 pass, 2140 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2786 | 2779 | -13% | -1% | 2749 | -21% | -5% | 2667 | -24% | -10% | 14% of 2779 | +33190% |
| soltracker | 4181 | 4157 | -16% | -49% | 4078 | -29% | -60% | 3751 | -40% | -64% | 15% of 4160 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8024 | 7989 | -14% | -20% | 7881 | -26% | -48% | 7477 | -33% | -54% | 18% of 7996 | +11638% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2140 | 2133 | -6% | -4% | 2107 | -32% | -38% | 1993 | -34% | -52% | 22% of 2134 | +43313% |
| pass | 5884 | 5856 | -17% | -27% | 5774 | -23% | -49% | 5484 | -33% | -55% | 16% of 5862 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5185 | 5158 | -17% | -47% | 5069 | -30% | -59% | 4719 | -40% | -64% | 17% of 5162 | +100% |
| yes | 2839 | 2831 | -8% | -0% | 2812 | -17% | -3% | 2758 | -22% | -8% | 19% of 2834 | +32446% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5212 | 5184 | -15% | -40% | 5106 | -28% | -56% | 4796 | -39% | -61% | 20% of 5191 | +98% |
| yes | 2786 | 2779 | -13% | -1% | 2749 | -21% | -5% | 2667 | -24% | -10% | 14% of 2779 | +33190% |
