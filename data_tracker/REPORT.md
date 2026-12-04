# Coin tracker

Updated 2026-12-04 00:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4136 (each once, at first sight)
- Scam filter: 2939 pass, 1197 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 637 | 626 | -5% | -18% | 590 | -38% | -53% | 434 | -50% | -70% | 34% of 630 | +84% |
| jup_trend | 1853 | 1840 | -9% | -0% | 1781 | -12% | -2% | 1583 | -15% | -4% | 9% of 1840 | +51197% |
| soltracker | 1763 | 1732 | -11% | -51% | 1613 | -20% | -60% | 1280 | -35% | -63% | 12% of 1733 | +128% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4136 | 4082 | -10% | -7% | 3870 | -18% | -28% | 3198 | -26% | -41% | 14% of 4087 | +23624% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1197 | 1187 | -3% | -1% | 1137 | -25% | -8% | 954 | -25% | -14% | 15% of 1187 | +80220% |
| pass | 2939 | 2895 | -12% | -11% | 2733 | -15% | -36% | 2244 | -27% | -47% | 13% of 2900 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2219 | 2180 | -12% | -50% | 2033 | -24% | -60% | 1601 | -39% | -65% | 15% of 2182 | +118% |
| yes | 1917 | 1902 | -6% | -0% | 1837 | -11% | -2% | 1597 | -14% | -3% | 12% of 1905 | +49638% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2269 | 2228 | -10% | -46% | 2075 | -23% | -58% | 1615 | -37% | -63% | 18% of 2233 | +117% |
| yes | 1853 | 1840 | -9% | -0% | 1781 | -12% | -2% | 1583 | -15% | -4% | 9% of 1840 | +51197% |
