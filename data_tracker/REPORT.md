# Coin tracker

Updated 2026-12-19 23:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13952 (each once, at first sight)
- Scam filter: 9847 pass, 4105 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3999 | 3997 | -16% | -4% | 3959 | -27% | -15% | 3895 | -32% | -27% | 20% of 3997 | +23072% |
| soltracker | 8962 | 8916 | -19% | -51% | 8794 | -31% | -60% | 8543 | -36% | -64% | 16% of 8923 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13952 | 13900 | -17% | -39% | 13743 | -29% | -56% | 13429 | -34% | -61% | 18% of 13911 | +6718% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4105 | 4084 | -11% | -30% | 4023 | -39% | -60% | 3901 | -41% | -65% | 23% of 4088 | +22735% |
| pass | 9847 | 9816 | -19% | -40% | 9720 | -25% | -55% | 9528 | -31% | -60% | 16% of 9823 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10270 | 10223 | -20% | -51% | 10089 | -32% | -61% | 9815 | -37% | -65% | 17% of 10231 | +103% |
| yes | 3682 | 3677 | -9% | -1% | 3654 | -22% | -6% | 3614 | -27% | -13% | 22% of 3680 | +24988% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9927 | 9877 | -17% | -48% | 9758 | -30% | -59% | 9508 | -35% | -63% | 18% of 9888 | +103% |
| yes | 3999 | 3997 | -16% | -4% | 3959 | -27% | -15% | 3895 | -32% | -27% | 20% of 3997 | +23072% |
