# Coin tracker

Updated 2026-12-14 12:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10627 (each once, at first sight)
- Scam filter: 7707 pass, 2920 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3350 | 3343 | -14% | -2% | 3326 | -24% | -9% | 3270 | -28% | -18% | 17% of 3343 | +27447% |
| soltracker | 6256 | 6240 | -18% | -51% | 6154 | -32% | -60% | 5763 | -36% | -65% | 15% of 6243 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10627 | 10600 | -16% | -31% | 10499 | -29% | -54% | 10056 | -33% | -59% | 18% of 10607 | +8761% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2920 | 2909 | -10% | -14% | 2872 | -37% | -56% | 2702 | -38% | -62% | 23% of 2910 | +31810% |
| pass | 7707 | 7691 | -18% | -35% | 7627 | -26% | -53% | 7354 | -31% | -59% | 16% of 7697 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7398 | 7379 | -19% | -50% | 7288 | -33% | -61% | 6892 | -37% | -65% | 17% of 7383 | +100% |
| yes | 3229 | 3221 | -8% | -1% | 3211 | -19% | -4% | 3164 | -24% | -10% | 21% of 3224 | +28424% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7251 | 7231 | -17% | -46% | 7147 | -31% | -58% | 6760 | -36% | -63% | 19% of 7238 | +99% |
| yes | 3350 | 3343 | -14% | -2% | 3326 | -24% | -9% | 3270 | -28% | -18% | 17% of 3343 | +27447% |
