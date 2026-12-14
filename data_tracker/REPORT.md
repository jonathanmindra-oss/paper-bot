# Coin tracker

Updated 2026-12-14 06:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10481 (each once, at first sight)
- Scam filter: 7624 pass, 2857 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3326 | 3321 | -14% | -2% | 3312 | -24% | -9% | 3245 | -28% | -18% | 17% of 3321 | +27562% |
| soltracker | 6132 | 6119 | -18% | -51% | 6037 | -32% | -61% | 5677 | -36% | -65% | 16% of 6122 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10481 | 10459 | -16% | -31% | 10368 | -29% | -54% | 9945 | -33% | -59% | 18% of 10466 | +8871% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2857 | 2850 | -9% | -13% | 2813 | -37% | -56% | 2664 | -38% | -62% | 23% of 2851 | +32476% |
| pass | 7624 | 7609 | -18% | -36% | 7555 | -26% | -53% | 7281 | -31% | -59% | 16% of 7615 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7267 | 7251 | -19% | -51% | 7169 | -33% | -61% | 6805 | -37% | -65% | 17% of 7255 | +101% |
| yes | 3214 | 3208 | -8% | -1% | 3199 | -19% | -4% | 3140 | -24% | -10% | 21% of 3211 | +28530% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7129 | 7112 | -16% | -46% | 7030 | -31% | -58% | 6674 | -35% | -63% | 19% of 7119 | +100% |
| yes | 3326 | 3321 | -14% | -2% | 3312 | -24% | -9% | 3245 | -28% | -18% | 17% of 3321 | +27562% |
