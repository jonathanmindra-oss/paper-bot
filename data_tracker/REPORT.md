# Coin tracker

Updated 2026-12-04 20:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4830 (each once, at first sight)
- Scam filter: 3477 pass, 1353 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 811 | 799 | -6% | -9% | 744 | -32% | -36% | 608 | -47% | -66% | 34% of 803 | +71% |
| jup_trend | 1993 | 1980 | -10% | -1% | 1935 | -14% | -3% | 1817 | -17% | -4% | 10% of 1980 | +47126% |
| soltracker | 2155 | 2133 | -12% | -50% | 2011 | -20% | -59% | 1682 | -39% | -63% | 13% of 2136 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4830 | 4783 | -11% | -8% | 4568 | -19% | -32% | 3992 | -30% | -47% | 15% of 4790 | +20028% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1353 | 1344 | -5% | -2% | 1290 | -26% | -10% | 1168 | -28% | -22% | 17% of 1345 | +70715% |
| pass | 3477 | 3439 | -13% | -13% | 3278 | -16% | -38% | 2824 | -30% | -51% | 14% of 3445 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2726 | 2696 | -13% | -48% | 2534 | -24% | -59% | 2115 | -41% | -64% | 15% of 2700 | +117% |
| yes | 2104 | 2087 | -7% | -0% | 2034 | -12% | -2% | 1877 | -16% | -4% | 14% of 2090 | +44833% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2823 | 2789 | -11% | -40% | 2619 | -22% | -56% | 2161 | -40% | -63% | 18% of 2796 | +114% |
| yes | 1993 | 1980 | -10% | -1% | 1935 | -14% | -3% | 1817 | -17% | -4% | 10% of 1980 | +47126% |
