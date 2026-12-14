# Coin tracker

Updated 2026-12-14 12:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10626 (each once, at first sight)
- Scam filter: 7706 pass, 2920 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3349 | 3342 | -14% | -2% | 3326 | -24% | -9% | 3269 | -28% | -18% | 17% of 3342 | +27447% |
| soltracker | 6256 | 6240 | -18% | -51% | 6130 | -32% | -61% | 5763 | -36% | -65% | 15% of 6243 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10626 | 10599 | -16% | -31% | 10475 | -29% | -54% | 10055 | -33% | -59% | 18% of 10606 | +8781% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2920 | 2909 | -10% | -14% | 2856 | -37% | -56% | 2702 | -38% | -62% | 23% of 2910 | +31988% |
| pass | 7706 | 7690 | -18% | -36% | 7619 | -26% | -53% | 7353 | -31% | -59% | 16% of 7696 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7397 | 7379 | -19% | -50% | 7264 | -33% | -61% | 6892 | -37% | -65% | 17% of 7383 | +100% |
| yes | 3229 | 3220 | -8% | -1% | 3211 | -19% | -4% | 3163 | -24% | -10% | 21% of 3223 | +28424% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7251 | 7231 | -17% | -46% | 7123 | -31% | -58% | 6760 | -36% | -63% | 19% of 7238 | +100% |
| yes | 3349 | 3342 | -14% | -2% | 3326 | -24% | -9% | 3269 | -28% | -18% | 17% of 3342 | +27447% |
