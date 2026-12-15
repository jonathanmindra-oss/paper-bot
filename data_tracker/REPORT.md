# Coin tracker

Updated 2026-12-15 12:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11219 (each once, at first sight)
- Scam filter: 8090 pass, 3129 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3470 | 3468 | -15% | -2% | 3448 | -25% | -10% | 3345 | -29% | -18% | 18% of 3468 | +26479% |
| soltracker | 6730 | 6706 | -19% | -51% | 6635 | -32% | -61% | 6250 | -36% | -65% | 16% of 6710 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11219 | 11189 | -17% | -33% | 11098 | -29% | -54% | 10612 | -33% | -60% | 18% of 11197 | +8294% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3129 | 3120 | -11% | -17% | 3087 | -38% | -57% | 2915 | -39% | -63% | 23% of 3121 | +29601% |
| pass | 8090 | 8069 | -19% | -37% | 8011 | -25% | -54% | 7697 | -31% | -59% | 16% of 8076 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7899 | 7873 | -20% | -51% | 7796 | -33% | -61% | 7390 | -37% | -65% | 17% of 7878 | +100% |
| yes | 3320 | 3316 | -8% | -1% | 3302 | -20% | -5% | 3222 | -24% | -11% | 21% of 3319 | +27643% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7723 | 7695 | -17% | -46% | 7624 | -31% | -58% | 7241 | -35% | -63% | 19% of 7703 | +100% |
| yes | 3470 | 3468 | -15% | -2% | 3448 | -25% | -10% | 3345 | -29% | -18% | 18% of 3468 | +26479% |
