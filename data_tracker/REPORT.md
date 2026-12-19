# Coin tracker

Updated 2026-12-19 21:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13876 (each once, at first sight)
- Scam filter: 9801 pass, 4075 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3986 | 3976 | -16% | -4% | 3950 | -27% | -15% | 3881 | -32% | -27% | 20% of 3976 | +23124% |
| soltracker | 8898 | 8859 | -18% | -51% | 8731 | -31% | -60% | 8481 | -36% | -64% | 16% of 8866 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13876 | 13824 | -17% | -38% | 13671 | -29% | -56% | 13354 | -34% | -61% | 18% of 13835 | +6753% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4075 | 4055 | -11% | -30% | 3993 | -39% | -60% | 3874 | -41% | -65% | 23% of 4059 | +22904% |
| pass | 9801 | 9769 | -19% | -40% | 9678 | -25% | -55% | 9480 | -32% | -60% | 16% of 9776 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10201 | 10157 | -19% | -51% | 10020 | -32% | -61% | 9752 | -37% | -65% | 17% of 10165 | +103% |
| yes | 3675 | 3667 | -9% | -1% | 3651 | -22% | -6% | 3602 | -27% | -13% | 22% of 3670 | +25008% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9864 | 9822 | -17% | -48% | 9695 | -30% | -59% | 9447 | -35% | -63% | 18% of 9833 | +103% |
| yes | 3986 | 3976 | -16% | -4% | 3950 | -27% | -15% | 3881 | -32% | -27% | 20% of 3976 | +23124% |
