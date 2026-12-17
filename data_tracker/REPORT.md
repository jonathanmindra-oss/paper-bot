# Coin tracker

Updated 2026-12-17 20:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12686 (each once, at first sight)
- Scam filter: 9028 pass, 3658 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3752 | 3747 | -16% | -3% | 3715 | -26% | -13% | 3637 | -30% | -22% | 19% of 3747 | +24581% |
| soltracker | 7929 | 7892 | -18% | -51% | 7774 | -30% | -61% | 7416 | -36% | -65% | 16% of 7899 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12686 | 12640 | -17% | -37% | 12491 | -28% | -55% | 12060 | -34% | -61% | 18% of 12651 | +7382% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3658 | 3646 | -11% | -27% | 3595 | -38% | -60% | 3443 | -41% | -64% | 23% of 3650 | +25429% |
| pass | 9028 | 8994 | -19% | -39% | 8896 | -24% | -54% | 8617 | -31% | -59% | 16% of 9001 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9170 | 9129 | -19% | -51% | 9003 | -31% | -61% | 8628 | -37% | -65% | 17% of 9137 | +104% |
| yes | 3516 | 3511 | -10% | -1% | 3488 | -21% | -5% | 3432 | -25% | -12% | 22% of 3514 | +26173% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8908 | 8867 | -17% | -48% | 8750 | -29% | -59% | 8397 | -35% | -63% | 18% of 8878 | +104% |
| yes | 3752 | 3747 | -16% | -3% | 3715 | -26% | -13% | 3637 | -30% | -22% | 19% of 3747 | +24581% |
