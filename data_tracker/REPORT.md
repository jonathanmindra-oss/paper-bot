# Coin tracker

Updated 2026-12-20 12:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14192 (each once, at first sight)
- Scam filter: 10006 pass, 4186 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4041 | 4039 | -16% | -4% | 4028 | -28% | -17% | 3941 | -32% | -28% | 20% of 4039 | +22677% |
| soltracker | 9161 | 9138 | -19% | -51% | 9063 | -30% | -60% | 8677 | -35% | -64% | 16% of 9145 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14192 | 14163 | -17% | -39% | 14077 | -29% | -56% | 13609 | -34% | -61% | 18% of 14174 | +6562% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4186 | 4175 | -12% | -31% | 4138 | -37% | -60% | 3967 | -41% | -65% | 23% of 4179 | +22109% |
| pass | 10006 | 9988 | -19% | -40% | 9939 | -26% | -55% | 9642 | -31% | -60% | 16% of 9995 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10478 | 10453 | -20% | -51% | 10377 | -31% | -61% | 9964 | -36% | -65% | 17% of 10461 | +104% |
| yes | 3714 | 3710 | -10% | -1% | 3700 | -22% | -6% | 3645 | -27% | -14% | 22% of 3713 | +24678% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10125 | 10098 | -17% | -48% | 10023 | -29% | -59% | 9642 | -35% | -63% | 18% of 10109 | +104% |
| yes | 4041 | 4039 | -16% | -4% | 4028 | -28% | -17% | 3941 | -32% | -28% | 20% of 4039 | +22677% |
