# Coin tracker

Updated 2026-12-12 23:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9773 (each once, at first sight)
- Scam filter: 7167 pass, 2606 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3208 | 3198 | -14% | -2% | 3169 | -23% | -9% | 3071 | -27% | -15% | 17% of 3198 | +28803% |
| soltracker | 5537 | 5513 | -17% | -50% | 5392 | -31% | -60% | 5079 | -35% | -64% | 15% of 5516 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9773 | 9736 | -15% | -28% | 9587 | -28% | -52% | 9181 | -32% | -58% | 18% of 9743 | +9586% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2606 | 2594 | -8% | -8% | 2537 | -35% | -52% | 2411 | -36% | -59% | 23% of 2595 | +35997% |
| pass | 7167 | 7142 | -18% | -34% | 7050 | -25% | -52% | 6770 | -30% | -58% | 17% of 7148 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6660 | 6633 | -18% | -49% | 6499 | -32% | -60% | 6160 | -36% | -65% | 17% of 6637 | +102% |
| yes | 3113 | 3103 | -8% | -1% | 3088 | -19% | -4% | 3021 | -23% | -9% | 21% of 3106 | +29553% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6539 | 6512 | -16% | -44% | 6392 | -30% | -57% | 6084 | -34% | -62% | 19% of 6519 | +101% |
| yes | 3208 | 3198 | -14% | -2% | 3169 | -23% | -9% | 3071 | -27% | -15% | 17% of 3198 | +28803% |
