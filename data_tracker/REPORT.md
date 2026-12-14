# Coin tracker

Updated 2026-12-14 17:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10744 (each once, at first sight)
- Scam filter: 7779 pass, 2965 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3378 | 3368 | -14% | -2% | 3342 | -24% | -9% | 3289 | -28% | -18% | 17% of 3368 | +27316% |
| soltracker | 6345 | 6315 | -18% | -51% | 6241 | -31% | -60% | 5867 | -36% | -65% | 16% of 6318 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10744 | 10700 | -16% | -32% | 10600 | -28% | -54% | 10176 | -33% | -59% | 18% of 10707 | +8679% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2965 | 2948 | -10% | -15% | 2909 | -37% | -56% | 2741 | -38% | -62% | 23% of 2949 | +31406% |
| pass | 7779 | 7752 | -18% | -36% | 7691 | -25% | -53% | 7435 | -32% | -59% | 16% of 7758 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7493 | 7460 | -19% | -50% | 7380 | -32% | -61% | 6998 | -38% | -65% | 17% of 7464 | +101% |
| yes | 3251 | 3240 | -8% | -1% | 3220 | -19% | -4% | 3178 | -24% | -10% | 21% of 3243 | +28345% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7340 | 7306 | -17% | -46% | 7232 | -30% | -58% | 6861 | -36% | -63% | 19% of 7313 | +100% |
| yes | 3378 | 3368 | -14% | -2% | 3342 | -24% | -9% | 3289 | -28% | -18% | 17% of 3368 | +27316% |
