# Coin tracker

Updated 2026-12-19 21:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13895 (each once, at first sight)
- Scam filter: 9813 pass, 4082 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3991 | 3981 | -16% | -4% | 3951 | -27% | -15% | 3885 | -32% | -27% | 20% of 3981 | +23118% |
| soltracker | 8913 | 8877 | -18% | -51% | 8746 | -31% | -60% | 8496 | -36% | -64% | 16% of 8884 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13895 | 13847 | -17% | -38% | 13687 | -29% | -56% | 13373 | -34% | -61% | 18% of 13858 | +6745% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4082 | 4062 | -11% | -30% | 4000 | -39% | -60% | 3879 | -41% | -65% | 23% of 4066 | +22864% |
| pass | 9813 | 9785 | -19% | -40% | 9687 | -25% | -55% | 9494 | -32% | -60% | 16% of 9792 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10219 | 10177 | -19% | -51% | 10036 | -32% | -61% | 9768 | -37% | -65% | 17% of 10185 | +103% |
| yes | 3676 | 3670 | -9% | -1% | 3651 | -22% | -6% | 3605 | -27% | -13% | 22% of 3673 | +25008% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9878 | 9840 | -17% | -48% | 9710 | -30% | -59% | 9462 | -35% | -63% | 18% of 9851 | +103% |
| yes | 3991 | 3981 | -16% | -4% | 3951 | -27% | -15% | 3885 | -32% | -27% | 20% of 3981 | +23118% |
