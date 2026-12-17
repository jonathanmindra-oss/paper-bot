# Coin tracker

Updated 2026-12-17 22:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12769 (each once, at first sight)
- Scam filter: 9093 pass, 3676 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3780 | 3767 | -16% | -3% | 3731 | -26% | -13% | 3658 | -30% | -23% | 19% of 3767 | +24476% |
| soltracker | 7985 | 7947 | -18% | -51% | 7825 | -30% | -61% | 7486 | -36% | -65% | 16% of 7954 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12769 | 12715 | -17% | -37% | 12558 | -28% | -55% | 12151 | -34% | -61% | 18% of 12726 | +7343% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3676 | 3661 | -11% | -27% | 3619 | -38% | -60% | 3475 | -41% | -64% | 23% of 3665 | +25261% |
| pass | 9093 | 9054 | -19% | -39% | 8939 | -24% | -54% | 8676 | -31% | -60% | 16% of 9061 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9231 | 9191 | -20% | -51% | 9058 | -31% | -61% | 8706 | -37% | -65% | 17% of 9199 | +104% |
| yes | 3538 | 3524 | -10% | -1% | 3500 | -21% | -6% | 3445 | -25% | -12% | 22% of 3527 | +26083% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8963 | 8922 | -17% | -48% | 8801 | -29% | -59% | 8467 | -35% | -63% | 18% of 8933 | +104% |
| yes | 3780 | 3767 | -16% | -3% | 3731 | -26% | -13% | 3658 | -30% | -23% | 19% of 3767 | +24476% |
