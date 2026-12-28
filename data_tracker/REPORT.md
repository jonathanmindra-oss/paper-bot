# Coin tracker

Updated 2026-12-28 03:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18920 (each once, at first sight)
- Scam filter: 12993 pass, 5927 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4963 | 4955 | -18% | -9% | 4932 | -30% | -33% | 4856 | -35% | -50% | 22% of 4955 | +18537% |
| soltracker | 13029 | 13006 | -19% | -51% | 12906 | -33% | -60% | 12564 | -36% | -64% | 16% of 13013 | +104% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18920 | 18885 | -18% | -44% | 18765 | -32% | -58% | 18355 | -35% | -63% | 18% of 18896 | +4946% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5927 | 5917 | -14% | -40% | 5869 | -40% | -61% | 5707 | -42% | -65% | 23% of 5921 | +15620% |
| pass | 12993 | 12968 | -20% | -44% | 12896 | -28% | -56% | 12648 | -32% | -61% | 16% of 12975 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14591 | 14566 | -20% | -51% | 14463 | -34% | -61% | 14100 | -37% | -65% | 17% of 14574 | +101% |
| yes | 4329 | 4319 | -10% | -2% | 4302 | -23% | -10% | 4255 | -28% | -19% | 24% of 4322 | +21237% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13931 | 13904 | -18% | -49% | 13807 | -32% | -59% | 13473 | -35% | -63% | 17% of 13915 | +101% |
| yes | 4963 | 4955 | -18% | -9% | 4932 | -30% | -33% | 4856 | -35% | -50% | 22% of 4955 | +18537% |
