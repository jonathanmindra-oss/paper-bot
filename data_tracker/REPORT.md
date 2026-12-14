# Coin tracker

Updated 2026-12-14 11:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10597 (each once, at first sight)
- Scam filter: 7689 pass, 2908 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3342 | 3339 | -14% | -2% | 3320 | -24% | -9% | 3266 | -28% | -18% | 17% of 3339 | +27496% |
| soltracker | 6234 | 6212 | -18% | -51% | 6120 | -32% | -61% | 5746 | -36% | -65% | 15% of 6215 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10597 | 10568 | -16% | -31% | 10459 | -29% | -54% | 10035 | -33% | -59% | 18% of 10575 | +8794% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2908 | 2901 | -10% | -13% | 2850 | -37% | -56% | 2698 | -38% | -62% | 23% of 2902 | +32055% |
| pass | 7689 | 7667 | -18% | -35% | 7609 | -26% | -53% | 7337 | -31% | -59% | 16% of 7673 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7374 | 7352 | -19% | -50% | 7252 | -33% | -61% | 6875 | -37% | -65% | 17% of 7356 | +100% |
| yes | 3223 | 3216 | -8% | -1% | 3207 | -19% | -4% | 3160 | -24% | -10% | 21% of 3219 | +28459% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7229 | 7203 | -16% | -46% | 7113 | -31% | -58% | 6743 | -35% | -63% | 19% of 7210 | +100% |
| yes | 3342 | 3339 | -14% | -2% | 3320 | -24% | -9% | 3266 | -28% | -18% | 17% of 3339 | +27496% |
