# Coin tracker

Updated 2026-12-15 14:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11287 (each once, at first sight)
- Scam filter: 8133 pass, 3154 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3480 | 3476 | -14% | -2% | 3463 | -25% | -10% | 3359 | -29% | -18% | 18% of 3476 | +26364% |
| soltracker | 6788 | 6764 | -19% | -51% | 6672 | -32% | -61% | 6293 | -36% | -65% | 16% of 6768 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11287 | 11255 | -16% | -33% | 11150 | -29% | -54% | 10669 | -33% | -60% | 18% of 11263 | +8255% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3154 | 3145 | -11% | -18% | 3106 | -38% | -57% | 2934 | -39% | -63% | 23% of 3146 | +29420% |
| pass | 8133 | 8110 | -19% | -37% | 8044 | -26% | -54% | 7735 | -31% | -59% | 16% of 8117 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7962 | 7934 | -20% | -51% | 7837 | -33% | -61% | 7436 | -37% | -65% | 17% of 7939 | +100% |
| yes | 3325 | 3321 | -8% | -1% | 3313 | -20% | -5% | 3233 | -24% | -11% | 21% of 3324 | +27552% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7781 | 7753 | -17% | -46% | 7661 | -31% | -58% | 7284 | -36% | -63% | 19% of 7761 | +99% |
| yes | 3480 | 3476 | -14% | -2% | 3463 | -25% | -10% | 3359 | -29% | -18% | 18% of 3476 | +26364% |
