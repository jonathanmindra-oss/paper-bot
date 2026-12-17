# Coin tracker

Updated 2026-12-17 20:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12669 (each once, at first sight)
- Scam filter: 9015 pass, 3654 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3752 | 3744 | -16% | -3% | 3715 | -26% | -13% | 3636 | -30% | -22% | 19% of 3744 | +24581% |
| soltracker | 7912 | 7881 | -18% | -51% | 7759 | -30% | -61% | 7416 | -36% | -65% | 16% of 7888 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12669 | 12626 | -17% | -37% | 12476 | -28% | -55% | 12059 | -34% | -61% | 18% of 12637 | +7391% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3654 | 3642 | -11% | -27% | 3589 | -38% | -60% | 3443 | -41% | -64% | 23% of 3646 | +25472% |
| pass | 9015 | 8984 | -19% | -39% | 8887 | -24% | -54% | 8616 | -31% | -59% | 16% of 8991 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9153 | 9118 | -19% | -51% | 8988 | -31% | -61% | 8627 | -37% | -65% | 17% of 9126 | +104% |
| yes | 3516 | 3508 | -10% | -1% | 3488 | -21% | -5% | 3432 | -25% | -12% | 22% of 3511 | +26173% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8891 | 8856 | -17% | -48% | 8735 | -29% | -59% | 8397 | -35% | -63% | 18% of 8867 | +104% |
| yes | 3752 | 3744 | -16% | -3% | 3715 | -26% | -13% | 3636 | -30% | -22% | 19% of 3744 | +24581% |
