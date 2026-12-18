# Coin tracker

Updated 2026-12-18 05:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12942 (each once, at first sight)
- Scam filter: 9215 pass, 3727 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3815 | 3814 | -16% | -3% | 3783 | -27% | -14% | 3690 | -31% | -24% | 19% of 3814 | +24140% |
| soltracker | 8124 | 8101 | -19% | -51% | 7980 | -30% | -61% | 7619 | -36% | -65% | 16% of 8108 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12942 | 12914 | -17% | -38% | 12763 | -29% | -56% | 12315 | -34% | -61% | 18% of 12925 | +7226% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3727 | 3718 | -12% | -28% | 3673 | -38% | -60% | 3533 | -41% | -64% | 23% of 3722 | +24891% |
| pass | 9215 | 9196 | -19% | -40% | 9090 | -25% | -55% | 8782 | -31% | -60% | 16% of 9203 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9377 | 9353 | -20% | -51% | 9225 | -31% | -61% | 8845 | -37% | -65% | 17% of 9361 | +103% |
| yes | 3565 | 3561 | -10% | -1% | 3538 | -22% | -6% | 3470 | -26% | -12% | 22% of 3564 | +25804% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9101 | 9074 | -17% | -48% | 8954 | -29% | -59% | 8599 | -35% | -63% | 18% of 9085 | +103% |
| yes | 3815 | 3814 | -16% | -3% | 3783 | -27% | -14% | 3690 | -31% | -24% | 19% of 3814 | +24140% |
