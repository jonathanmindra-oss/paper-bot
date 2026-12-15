# Coin tracker

Updated 2026-12-15 19:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11411 (each once, at first sight)
- Scam filter: 8200 pass, 3211 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3503 | 3497 | -15% | -2% | 3473 | -25% | -10% | 3389 | -29% | -19% | 18% of 3497 | +26288% |
| soltracker | 6889 | 6856 | -19% | -51% | 6756 | -32% | -61% | 6386 | -36% | -65% | 16% of 6860 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11411 | 11368 | -17% | -34% | 11244 | -29% | -54% | 10792 | -33% | -60% | 18% of 11376 | +8187% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3211 | 3194 | -11% | -19% | 3142 | -38% | -58% | 2978 | -39% | -63% | 23% of 3195 | +29084% |
| pass | 8200 | 8174 | -19% | -37% | 8102 | -26% | -54% | 7814 | -31% | -59% | 16% of 8181 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8069 | 8034 | -20% | -51% | 7925 | -33% | -61% | 7537 | -37% | -65% | 17% of 8039 | +100% |
| yes | 3342 | 3334 | -8% | -1% | 3319 | -20% | -5% | 3255 | -24% | -11% | 21% of 3337 | +27502% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7882 | 7845 | -17% | -47% | 7745 | -31% | -58% | 7377 | -36% | -63% | 18% of 7853 | +99% |
| yes | 3503 | 3497 | -15% | -2% | 3473 | -25% | -10% | 3389 | -29% | -19% | 18% of 3497 | +26288% |
