# Coin tracker

Updated 2026-12-14 11:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10606 (each once, at first sight)
- Scam filter: 7696 pass, 2910 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3342 | 3339 | -14% | -2% | 3321 | -24% | -9% | 3266 | -28% | -18% | 17% of 3339 | +27488% |
| soltracker | 6243 | 6223 | -18% | -51% | 6120 | -32% | -61% | 5746 | -36% | -65% | 15% of 6226 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10606 | 10579 | -16% | -31% | 10460 | -29% | -54% | 10035 | -33% | -59% | 18% of 10586 | +8793% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2910 | 2905 | -10% | -14% | 2850 | -37% | -56% | 2698 | -38% | -62% | 23% of 2906 | +32055% |
| pass | 7696 | 7674 | -18% | -35% | 7610 | -26% | -53% | 7337 | -31% | -59% | 16% of 7680 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7383 | 7362 | -19% | -50% | 7252 | -33% | -61% | 6875 | -37% | -65% | 17% of 7366 | +100% |
| yes | 3223 | 3217 | -8% | -1% | 3208 | -19% | -4% | 3160 | -24% | -10% | 21% of 3220 | +28450% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7238 | 7214 | -16% | -46% | 7113 | -31% | -58% | 6743 | -35% | -63% | 19% of 7221 | +100% |
| yes | 3342 | 3339 | -14% | -2% | 3321 | -24% | -9% | 3266 | -28% | -18% | 17% of 3339 | +27488% |
