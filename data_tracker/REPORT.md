# Coin tracker

Updated 2026-12-15 05:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11093 (each once, at first sight)
- Scam filter: 8011 pass, 3082 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3446 | 3441 | -14% | -2% | 3422 | -24% | -10% | 3323 | -28% | -18% | 18% of 3441 | +26679% |
| soltracker | 6627 | 6610 | -19% | -51% | 6513 | -31% | -60% | 6120 | -36% | -65% | 16% of 6614 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11093 | 11067 | -16% | -33% | 10951 | -28% | -54% | 10462 | -33% | -60% | 18% of 11075 | +8404% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3082 | 3079 | -11% | -17% | 3033 | -37% | -57% | 2850 | -39% | -63% | 23% of 3080 | +30126% |
| pass | 8011 | 7988 | -18% | -37% | 7918 | -25% | -54% | 7612 | -31% | -59% | 16% of 7995 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7789 | 7770 | -20% | -51% | 7670 | -32% | -61% | 7252 | -37% | -65% | 17% of 7775 | +101% |
| yes | 3304 | 3297 | -8% | -1% | 3281 | -20% | -5% | 3210 | -24% | -11% | 21% of 3300 | +27819% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7621 | 7600 | -17% | -46% | 7503 | -30% | -58% | 7113 | -35% | -63% | 19% of 7608 | +100% |
| yes | 3446 | 3441 | -14% | -2% | 3422 | -24% | -10% | 3323 | -28% | -18% | 18% of 3441 | +26679% |
