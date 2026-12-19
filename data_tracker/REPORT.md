# Coin tracker

Updated 2026-12-19 21:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13877 (each once, at first sight)
- Scam filter: 9802 pass, 4075 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3987 | 3978 | -16% | -4% | 3950 | -27% | -15% | 3883 | -32% | -27% | 20% of 3978 | +23124% |
| soltracker | 8898 | 8859 | -18% | -51% | 8746 | -31% | -60% | 8481 | -36% | -64% | 16% of 8866 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13877 | 13826 | -17% | -38% | 13686 | -29% | -56% | 13356 | -34% | -61% | 18% of 13837 | +6746% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4075 | 4056 | -11% | -30% | 4000 | -39% | -60% | 3874 | -41% | -65% | 23% of 4060 | +22864% |
| pass | 9802 | 9770 | -19% | -40% | 9686 | -25% | -55% | 9482 | -32% | -60% | 16% of 9777 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10202 | 10158 | -19% | -51% | 10035 | -32% | -61% | 9753 | -37% | -65% | 17% of 10166 | +103% |
| yes | 3675 | 3668 | -9% | -1% | 3651 | -22% | -6% | 3603 | -27% | -13% | 22% of 3671 | +25008% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9864 | 9822 | -17% | -48% | 9710 | -30% | -59% | 9447 | -35% | -63% | 18% of 9833 | +103% |
| yes | 3987 | 3978 | -16% | -4% | 3950 | -27% | -15% | 3883 | -32% | -27% | 20% of 3978 | +23124% |
