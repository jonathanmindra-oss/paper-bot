# Coin tracker

Updated 2026-12-14 20:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10842 (each once, at first sight)
- Scam filter: 7844 pass, 2998 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3398 | 3391 | -14% | -2% | 3359 | -24% | -9% | 3295 | -29% | -18% | 17% of 3391 | +27178% |
| soltracker | 6423 | 6403 | -18% | -51% | 6281 | -31% | -60% | 5944 | -37% | -65% | 16% of 6406 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10842 | 10811 | -16% | -32% | 10657 | -28% | -54% | 10258 | -33% | -59% | 18% of 10818 | +8633% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2998 | 2985 | -10% | -16% | 2930 | -36% | -56% | 2774 | -38% | -63% | 23% of 2986 | +31182% |
| pass | 7844 | 7826 | -18% | -36% | 7727 | -25% | -53% | 7484 | -32% | -59% | 16% of 7832 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7577 | 7554 | -20% | -50% | 7424 | -32% | -61% | 7075 | -38% | -65% | 17% of 7558 | +101% |
| yes | 3265 | 3257 | -8% | -1% | 3233 | -19% | -4% | 3183 | -24% | -10% | 21% of 3260 | +28232% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7418 | 7394 | -17% | -46% | 7272 | -30% | -58% | 6937 | -36% | -63% | 19% of 7401 | +100% |
| yes | 3398 | 3391 | -14% | -2% | 3359 | -24% | -9% | 3295 | -29% | -18% | 17% of 3391 | +27178% |
