# Coin tracker

Updated 2026-12-19 10:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13600 (each once, at first sight)
- Scam filter: 9637 pass, 3963 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3938 | 3935 | -16% | -3% | 3919 | -27% | -15% | 3833 | -32% | -27% | 19% of 3935 | +23306% |
| soltracker | 8667 | 8640 | -19% | -51% | 8587 | -31% | -60% | 8220 | -37% | -65% | 16% of 8647 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13600 | 13566 | -17% | -38% | 13497 | -29% | -56% | 13050 | -35% | -61% | 18% of 13577 | +6838% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3963 | 3950 | -12% | -29% | 3920 | -39% | -60% | 3765 | -42% | -65% | 23% of 3954 | +23328% |
| pass | 9637 | 9616 | -19% | -40% | 9577 | -25% | -55% | 9285 | -32% | -60% | 16% of 9623 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9954 | 9925 | -20% | -51% | 9869 | -32% | -61% | 9476 | -38% | -65% | 17% of 9933 | +102% |
| yes | 3646 | 3641 | -9% | -1% | 3628 | -22% | -6% | 3574 | -26% | -13% | 22% of 3644 | +25166% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9636 | 9605 | -17% | -48% | 9552 | -30% | -59% | 9191 | -36% | -63% | 18% of 9616 | +102% |
| yes | 3938 | 3935 | -16% | -3% | 3919 | -27% | -15% | 3833 | -32% | -27% | 19% of 3935 | +23306% |
