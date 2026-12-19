# Coin tracker

Updated 2026-12-19 22:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13909 (each once, at first sight)
- Scam filter: 9823 pass, 4086 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3995 | 3988 | -16% | -4% | 3954 | -27% | -15% | 3888 | -32% | -27% | 20% of 3988 | +23101% |
| soltracker | 8923 | 8891 | -18% | -51% | 8768 | -31% | -60% | 8510 | -36% | -64% | 16% of 8898 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13909 | 13867 | -17% | -39% | 13712 | -29% | -56% | 13390 | -34% | -61% | 18% of 13878 | +6733% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4086 | 4071 | -11% | -30% | 4007 | -39% | -60% | 3887 | -41% | -65% | 23% of 4075 | +22824% |
| pass | 9823 | 9796 | -19% | -40% | 9705 | -25% | -55% | 9503 | -32% | -60% | 16% of 9803 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10231 | 10195 | -20% | -51% | 10060 | -32% | -61% | 9782 | -37% | -65% | 17% of 10203 | +103% |
| yes | 3678 | 3672 | -9% | -1% | 3652 | -22% | -6% | 3608 | -27% | -13% | 22% of 3675 | +25002% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9888 | 9853 | -17% | -48% | 9732 | -30% | -59% | 9476 | -35% | -63% | 18% of 9864 | +103% |
| yes | 3995 | 3988 | -16% | -4% | 3954 | -27% | -15% | 3888 | -32% | -27% | 20% of 3988 | +23101% |
