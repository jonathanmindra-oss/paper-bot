# Coin tracker

Updated 2026-12-18 21:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13365 (each once, at first sight)
- Scam filter: 9488 pass, 3877 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3884 | 3876 | -16% | -3% | 3851 | -27% | -15% | 3767 | -32% | -26% | 19% of 3876 | +23716% |
| soltracker | 8485 | 8463 | -19% | -51% | 8320 | -31% | -61% | 7950 | -36% | -65% | 16% of 8470 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13365 | 13331 | -17% | -38% | 13167 | -29% | -56% | 12718 | -35% | -61% | 18% of 13342 | +7007% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3877 | 3867 | -12% | -29% | 3809 | -39% | -60% | 3662 | -42% | -65% | 23% of 3871 | +24005% |
| pass | 9488 | 9464 | -19% | -40% | 9358 | -25% | -55% | 9056 | -32% | -60% | 16% of 9471 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9758 | 9733 | -20% | -51% | 9585 | -32% | -61% | 9194 | -38% | -65% | 17% of 9741 | +102% |
| yes | 3607 | 3598 | -9% | -1% | 3582 | -22% | -6% | 3524 | -26% | -13% | 22% of 3601 | +25489% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9455 | 9429 | -18% | -48% | 9290 | -30% | -59% | 8925 | -36% | -63% | 18% of 9440 | +102% |
| yes | 3884 | 3876 | -16% | -3% | 3851 | -27% | -15% | 3767 | -32% | -26% | 19% of 3876 | +23716% |
