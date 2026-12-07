# Coin tracker

Updated 2026-12-07 03:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6396 (each once, at first sight)
- Scam filter: 4629 pass, 1767 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1149 | 1140 | -9% | -9% | 1117 | -34% | -36% | 993 | -39% | -49% | 35% of 1144 | +68% |
| jup_trend | 2384 | 2378 | -11% | -1% | 2332 | -15% | -3% | 2243 | -20% | -6% | 12% of 2378 | +39114% |
| soltracker | 3026 | 3003 | -15% | -49% | 2905 | -27% | -60% | 2656 | -39% | -64% | 15% of 3006 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6396 | 6358 | -13% | -13% | 6191 | -23% | -41% | 5749 | -31% | -51% | 17% of 6365 | +14793% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1767 | 1758 | -5% | -2% | 1726 | -30% | -24% | 1590 | -31% | -36% | 20% of 1759 | +52843% |
| pass | 4629 | 4600 | -15% | -20% | 4465 | -20% | -45% | 4159 | -31% | -53% | 16% of 4606 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3860 | 3832 | -16% | -47% | 3707 | -28% | -59% | 3363 | -40% | -64% | 17% of 3836 | +107% |
| yes | 2536 | 2526 | -7% | -0% | 2484 | -15% | -3% | 2386 | -18% | -6% | 17% of 2529 | +36722% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3998 | 3966 | -14% | -40% | 3845 | -28% | -56% | 3492 | -38% | -61% | 20% of 3973 | +103% |
| yes | 2384 | 2378 | -11% | -1% | 2332 | -15% | -3% | 2243 | -20% | -6% | 12% of 2378 | +39114% |
