# Coin tracker

Updated 2026-12-15 15:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11302 (each once, at first sight)
- Scam filter: 8139 pass, 3163 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3483 | 3478 | -14% | -2% | 3464 | -25% | -10% | 3360 | -29% | -18% | 18% of 3478 | +26356% |
| soltracker | 6800 | 6770 | -19% | -51% | 6683 | -32% | -61% | 6302 | -36% | -65% | 16% of 6774 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11302 | 11263 | -16% | -33% | 11162 | -29% | -54% | 10679 | -33% | -60% | 18% of 11271 | +8246% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3163 | 3147 | -11% | -18% | 3112 | -38% | -57% | 2938 | -39% | -63% | 23% of 3148 | +29364% |
| pass | 8139 | 8116 | -19% | -37% | 8050 | -26% | -54% | 7741 | -31% | -59% | 16% of 8123 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7974 | 7942 | -20% | -51% | 7848 | -33% | -61% | 7445 | -37% | -65% | 17% of 7947 | +100% |
| yes | 3328 | 3321 | -8% | -1% | 3314 | -20% | -5% | 3234 | -24% | -11% | 21% of 3324 | +27543% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7793 | 7759 | -17% | -46% | 7672 | -31% | -58% | 7293 | -36% | -63% | 18% of 7767 | +99% |
| yes | 3483 | 3478 | -14% | -2% | 3464 | -25% | -10% | 3360 | -29% | -18% | 18% of 3478 | +26356% |
