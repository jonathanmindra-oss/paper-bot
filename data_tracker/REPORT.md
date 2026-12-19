# Coin tracker

Updated 2026-12-19 02:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13495 (each once, at first sight)
- Scam filter: 9572 pass, 3923 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3912 | 3906 | -16% | -3% | 3876 | -27% | -15% | 3807 | -32% | -26% | 19% of 3906 | +23564% |
| soltracker | 8588 | 8578 | -19% | -51% | 8453 | -31% | -61% | 8079 | -36% | -65% | 16% of 8585 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13495 | 13475 | -17% | -38% | 13321 | -29% | -56% | 12885 | -34% | -61% | 18% of 13486 | +6927% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3923 | 3917 | -13% | -29% | 3859 | -39% | -60% | 3709 | -41% | -65% | 23% of 3921 | +23695% |
| pass | 9572 | 9558 | -19% | -40% | 9462 | -25% | -55% | 9176 | -32% | -60% | 16% of 9565 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9867 | 9854 | -20% | -51% | 9723 | -32% | -61% | 9328 | -37% | -65% | 17% of 9862 | +102% |
| yes | 3628 | 3621 | -9% | -1% | 3598 | -22% | -6% | 3557 | -26% | -13% | 22% of 3624 | +25376% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9557 | 9543 | -18% | -48% | 9419 | -30% | -59% | 9052 | -36% | -63% | 18% of 9554 | +102% |
| yes | 3912 | 3906 | -16% | -3% | 3876 | -27% | -15% | 3807 | -32% | -26% | 19% of 3906 | +23564% |
