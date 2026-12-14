# Coin tracker

Updated 2026-12-14 17:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10733 (each once, at first sight)
- Scam filter: 7771 pass, 2962 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3376 | 3366 | -14% | -2% | 3341 | -24% | -9% | 3288 | -28% | -18% | 17% of 3366 | +27324% |
| soltracker | 6336 | 6305 | -18% | -51% | 6232 | -31% | -60% | 5867 | -36% | -65% | 16% of 6308 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10733 | 10688 | -16% | -32% | 10590 | -28% | -54% | 10175 | -33% | -59% | 18% of 10695 | +8687% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2962 | 2942 | -10% | -15% | 2907 | -37% | -56% | 2741 | -38% | -62% | 23% of 2943 | +31427% |
| pass | 7771 | 7746 | -18% | -36% | 7683 | -25% | -53% | 7434 | -32% | -59% | 16% of 7752 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7483 | 7449 | -19% | -50% | 7371 | -32% | -61% | 6998 | -38% | -65% | 17% of 7453 | +101% |
| yes | 3250 | 3239 | -8% | -1% | 3219 | -19% | -4% | 3177 | -24% | -10% | 21% of 3242 | +28354% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7331 | 7296 | -17% | -46% | 7223 | -30% | -58% | 6861 | -36% | -63% | 19% of 7303 | +100% |
| yes | 3376 | 3366 | -14% | -2% | 3341 | -24% | -9% | 3288 | -28% | -18% | 17% of 3366 | +27324% |
