# Coin tracker

Updated 2026-12-14 20:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10838 (each once, at first sight)
- Scam filter: 7841 pass, 2997 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3394 | 3389 | -14% | -2% | 3356 | -24% | -9% | 3295 | -29% | -18% | 17% of 3389 | +27202% |
| soltracker | 6423 | 6385 | -18% | -51% | 6281 | -31% | -60% | 5928 | -37% | -65% | 16% of 6388 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10838 | 10791 | -16% | -32% | 10654 | -28% | -54% | 10242 | -33% | -59% | 18% of 10798 | +8636% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2997 | 2978 | -10% | -15% | 2930 | -36% | -56% | 2770 | -38% | -63% | 23% of 2979 | +31182% |
| pass | 7841 | 7813 | -18% | -36% | 7724 | -25% | -53% | 7472 | -32% | -59% | 16% of 7819 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7576 | 7536 | -20% | -50% | 7423 | -32% | -61% | 7059 | -38% | -65% | 17% of 7540 | +101% |
| yes | 3262 | 3255 | -8% | -1% | 3231 | -19% | -4% | 3183 | -24% | -10% | 21% of 3258 | +28249% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7418 | 7376 | -17% | -46% | 7272 | -30% | -58% | 6921 | -36% | -63% | 19% of 7383 | +100% |
| yes | 3394 | 3389 | -14% | -2% | 3356 | -24% | -9% | 3295 | -29% | -18% | 17% of 3389 | +27202% |
