# Coin tracker

Updated 2026-12-15 15:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11313 (each once, at first sight)
- Scam filter: 8145 pass, 3168 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3486 | 3478 | -14% | -2% | 3464 | -25% | -10% | 3365 | -29% | -18% | 18% of 3478 | +26356% |
| soltracker | 6808 | 6784 | -19% | -51% | 6693 | -32% | -61% | 6306 | -36% | -65% | 16% of 6788 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11313 | 11277 | -16% | -33% | 11172 | -29% | -54% | 10688 | -33% | -60% | 18% of 11285 | +8239% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3168 | 3152 | -11% | -18% | 3114 | -38% | -57% | 2942 | -39% | -63% | 23% of 3153 | +29345% |
| pass | 8145 | 8125 | -19% | -37% | 8058 | -26% | -54% | 7746 | -31% | -59% | 16% of 8132 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7983 | 7956 | -20% | -51% | 7858 | -33% | -61% | 7449 | -37% | -65% | 17% of 7961 | +100% |
| yes | 3330 | 3321 | -8% | -1% | 3314 | -20% | -5% | 3239 | -24% | -11% | 21% of 3324 | +27543% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7801 | 7773 | -17% | -46% | 7682 | -31% | -58% | 7297 | -36% | -63% | 18% of 7781 | +99% |
| yes | 3486 | 3478 | -14% | -2% | 3464 | -25% | -10% | 3365 | -29% | -18% | 18% of 3478 | +26356% |
