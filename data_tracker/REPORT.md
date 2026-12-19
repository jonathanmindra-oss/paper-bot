# Coin tracker

Updated 2026-12-19 21:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13860 (each once, at first sight)
- Scam filter: 9794 pass, 4066 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3983 | 3972 | -16% | -4% | 3948 | -27% | -15% | 3877 | -32% | -27% | 20% of 3972 | +23136% |
| soltracker | 8884 | 8842 | -18% | -51% | 8731 | -31% | -60% | 8466 | -36% | -64% | 16% of 8849 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13860 | 13803 | -17% | -38% | 13669 | -29% | -56% | 13335 | -34% | -61% | 18% of 13814 | +6754% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4066 | 4045 | -11% | -30% | 3993 | -39% | -60% | 3869 | -41% | -65% | 23% of 4049 | +22904% |
| pass | 9794 | 9758 | -19% | -40% | 9676 | -25% | -55% | 9466 | -31% | -60% | 16% of 9765 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10186 | 10139 | -19% | -51% | 10019 | -32% | -61% | 9736 | -37% | -65% | 17% of 10147 | +103% |
| yes | 3674 | 3664 | -9% | -1% | 3650 | -22% | -6% | 3599 | -27% | -13% | 22% of 3667 | +25015% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9851 | 9805 | -17% | -48% | 9695 | -30% | -59% | 9432 | -35% | -63% | 18% of 9816 | +103% |
| yes | 3983 | 3972 | -16% | -4% | 3948 | -27% | -15% | 3877 | -32% | -27% | 20% of 3972 | +23136% |
