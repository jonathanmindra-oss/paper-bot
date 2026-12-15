# Coin tracker

Updated 2026-12-15 12:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11234 (each once, at first sight)
- Scam filter: 8099 pass, 3135 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3472 | 3470 | -15% | -2% | 3454 | -25% | -10% | 3350 | -29% | -18% | 18% of 3470 | +26433% |
| soltracker | 6743 | 6717 | -19% | -51% | 6639 | -32% | -61% | 6254 | -36% | -65% | 16% of 6721 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11234 | 11202 | -17% | -33% | 11108 | -29% | -54% | 10621 | -33% | -60% | 18% of 11210 | +8286% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3135 | 3125 | -11% | -18% | 3093 | -38% | -57% | 2919 | -39% | -63% | 23% of 3126 | +29543% |
| pass | 8099 | 8077 | -19% | -37% | 8015 | -25% | -54% | 7702 | -31% | -59% | 16% of 8084 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7913 | 7885 | -20% | -51% | 7801 | -33% | -61% | 7395 | -37% | -65% | 17% of 7890 | +100% |
| yes | 3321 | 3317 | -8% | -1% | 3307 | -20% | -5% | 3226 | -24% | -11% | 21% of 3320 | +27601% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7736 | 7706 | -17% | -46% | 7628 | -31% | -58% | 7245 | -35% | -63% | 19% of 7714 | +100% |
| yes | 3472 | 3470 | -15% | -2% | 3454 | -25% | -10% | 3350 | -29% | -18% | 18% of 3470 | +26433% |
