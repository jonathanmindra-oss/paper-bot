# Coin tracker

Updated 2026-12-19 09:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13587 (each once, at first sight)
- Scam filter: 9629 pass, 3958 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3938 | 3934 | -15% | -3% | 3918 | -27% | -15% | 3832 | -32% | -27% | 19% of 3934 | +23312% |
| soltracker | 8654 | 8631 | -19% | -51% | 8584 | -31% | -60% | 8220 | -37% | -65% | 16% of 8638 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13587 | 13556 | -17% | -38% | 13493 | -29% | -56% | 13049 | -35% | -61% | 18% of 13567 | +6840% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3958 | 3947 | -12% | -29% | 3920 | -39% | -60% | 3765 | -42% | -65% | 23% of 3951 | +23328% |
| pass | 9629 | 9609 | -19% | -40% | 9573 | -25% | -55% | 9284 | -32% | -60% | 16% of 9616 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9941 | 9916 | -20% | -51% | 9865 | -32% | -61% | 9476 | -38% | -65% | 17% of 9924 | +102% |
| yes | 3646 | 3640 | -9% | -1% | 3628 | -22% | -6% | 3573 | -26% | -13% | 22% of 3643 | +25166% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9623 | 9596 | -17% | -48% | 9549 | -30% | -59% | 9191 | -36% | -63% | 18% of 9607 | +102% |
| yes | 3938 | 3934 | -15% | -3% | 3918 | -27% | -15% | 3832 | -32% | -27% | 19% of 3934 | +23312% |
