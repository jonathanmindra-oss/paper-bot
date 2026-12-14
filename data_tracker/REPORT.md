# Coin tracker

Updated 2026-12-14 21:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10884 (each once, at first sight)
- Scam filter: 7870 pass, 3014 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3404 | 3395 | -14% | -2% | 3359 | -24% | -9% | 3297 | -29% | -18% | 17% of 3395 | +27178% |
| soltracker | 6460 | 6420 | -19% | -51% | 6302 | -31% | -60% | 5956 | -37% | -65% | 16% of 6423 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10884 | 10832 | -16% | -32% | 10678 | -28% | -54% | 10272 | -34% | -59% | 18% of 10839 | +8617% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3014 | 2996 | -10% | -16% | 2938 | -36% | -56% | 2775 | -38% | -63% | 23% of 2997 | +31097% |
| pass | 7870 | 7836 | -18% | -36% | 7740 | -25% | -53% | 7497 | -32% | -59% | 16% of 7842 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7615 | 7573 | -20% | -50% | 7445 | -32% | -61% | 7087 | -38% | -65% | 17% of 7577 | +102% |
| yes | 3269 | 3259 | -8% | -1% | 3233 | -19% | -4% | 3185 | -24% | -10% | 21% of 3262 | +28232% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7454 | 7411 | -17% | -46% | 7293 | -30% | -58% | 6949 | -36% | -63% | 19% of 7418 | +101% |
| yes | 3404 | 3395 | -14% | -2% | 3359 | -24% | -9% | 3297 | -29% | -18% | 17% of 3395 | +27178% |
