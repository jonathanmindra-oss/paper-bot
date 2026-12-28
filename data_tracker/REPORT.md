# Coin tracker

Updated 2026-12-28 01:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18873 (each once, at first sight)
- Scam filter: 12960 pass, 5913 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4951 | 4947 | -18% | -8% | 4919 | -30% | -33% | 4841 | -35% | -49% | 22% of 4947 | +18586% |
| soltracker | 12993 | 12970 | -19% | -51% | 12849 | -33% | -60% | 12526 | -36% | -64% | 16% of 12977 | +104% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18873 | 18843 | -18% | -44% | 18695 | -31% | -58% | 18302 | -35% | -63% | 18% of 18854 | +4964% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5913 | 5900 | -14% | -40% | 5841 | -40% | -61% | 5693 | -42% | -65% | 23% of 5904 | +15694% |
| pass | 12960 | 12943 | -20% | -44% | 12854 | -28% | -56% | 12609 | -32% | -61% | 16% of 12950 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14553 | 14529 | -20% | -51% | 14403 | -34% | -61% | 14055 | -37% | -65% | 17% of 14537 | +101% |
| yes | 4320 | 4314 | -10% | -2% | 4292 | -23% | -10% | 4247 | -28% | -19% | 24% of 4317 | +21286% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13896 | 13870 | -18% | -49% | 13750 | -32% | -59% | 13435 | -35% | -63% | 17% of 13881 | +101% |
| yes | 4951 | 4947 | -18% | -8% | 4919 | -30% | -33% | 4841 | -35% | -49% | 22% of 4947 | +18586% |
