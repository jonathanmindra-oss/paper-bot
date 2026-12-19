# Coin tracker

Updated 2026-12-19 01:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13488 (each once, at first sight)
- Scam filter: 9566 pass, 3922 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3908 | 3901 | -16% | -3% | 3871 | -27% | -15% | 3801 | -32% | -26% | 19% of 3901 | +23594% |
| soltracker | 8585 | 8561 | -19% | -51% | 8440 | -31% | -61% | 8054 | -36% | -65% | 16% of 8568 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13488 | 13453 | -17% | -38% | 13304 | -29% | -56% | 12854 | -34% | -61% | 18% of 13464 | +6935% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3922 | 3910 | -13% | -29% | 3851 | -39% | -60% | 3698 | -41% | -65% | 23% of 3914 | +23744% |
| pass | 9566 | 9543 | -19% | -40% | 9453 | -25% | -55% | 9156 | -32% | -60% | 16% of 9550 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9862 | 9836 | -20% | -51% | 9709 | -32% | -61% | 9301 | -37% | -65% | 17% of 9844 | +102% |
| yes | 3626 | 3617 | -9% | -1% | 3595 | -22% | -6% | 3553 | -26% | -13% | 22% of 3620 | +25397% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9554 | 9526 | -18% | -48% | 9407 | -30% | -59% | 9027 | -36% | -63% | 18% of 9537 | +102% |
| yes | 3908 | 3901 | -16% | -3% | 3871 | -27% | -15% | 3801 | -32% | -26% | 19% of 3901 | +23594% |
