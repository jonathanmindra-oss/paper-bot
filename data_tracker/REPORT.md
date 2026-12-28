# Coin tracker

Updated 2026-12-28 10:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19067 (each once, at first sight)
- Scam filter: 13079 pass, 5988 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4989 | 4986 | -18% | -9% | 4970 | -30% | -34% | 4877 | -35% | -50% | 22% of 4986 | +18397% |
| soltracker | 13151 | 13124 | -19% | -51% | 13046 | -33% | -60% | 12675 | -36% | -64% | 16% of 13131 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19067 | 19033 | -18% | -44% | 18939 | -32% | -58% | 18483 | -35% | -63% | 18% of 19044 | +4901% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5988 | 5973 | -14% | -40% | 5935 | -40% | -61% | 5754 | -42% | -65% | 23% of 5977 | +15446% |
| pass | 13079 | 13060 | -20% | -44% | 13004 | -28% | -56% | 12729 | -32% | -61% | 16% of 13067 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14718 | 14688 | -20% | -51% | 14607 | -34% | -61% | 14216 | -37% | -65% | 17% of 14696 | +100% |
| yes | 4349 | 4345 | -11% | -2% | 4332 | -23% | -10% | 4267 | -28% | -19% | 24% of 4348 | +21091% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14052 | 14021 | -18% | -49% | 13943 | -32% | -59% | 13580 | -35% | -63% | 17% of 14032 | +100% |
| yes | 4989 | 4986 | -18% | -9% | 4970 | -30% | -34% | 4877 | -35% | -50% | 22% of 4986 | +18397% |
