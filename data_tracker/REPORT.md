# Coin tracker

Updated 2026-12-04 20:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4817 (each once, at first sight)
- Scam filter: 3467 pass, 1350 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 811 | 799 | -6% | -9% | 743 | -32% | -36% | 607 | -47% | -66% | 34% of 803 | +71% |
| jup_trend | 1990 | 1979 | -10% | -1% | 1935 | -14% | -3% | 1816 | -17% | -4% | 10% of 1979 | +47126% |
| soltracker | 2145 | 2133 | -12% | -50% | 2003 | -20% | -59% | 1666 | -39% | -63% | 13% of 2136 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4817 | 4782 | -11% | -8% | 4559 | -19% | -32% | 3974 | -29% | -47% | 15% of 4789 | +20067% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1350 | 1344 | -5% | -2% | 1287 | -26% | -10% | 1163 | -28% | -22% | 17% of 1345 | +70879% |
| pass | 3467 | 3438 | -13% | -13% | 3272 | -16% | -38% | 2811 | -30% | -51% | 14% of 3444 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2717 | 2695 | -13% | -48% | 2525 | -24% | -59% | 2098 | -41% | -64% | 15% of 2699 | +117% |
| yes | 2100 | 2087 | -7% | -0% | 2034 | -12% | -2% | 1876 | -16% | -4% | 14% of 2090 | +44833% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2813 | 2789 | -11% | -40% | 2610 | -22% | -56% | 2144 | -40% | -63% | 18% of 2796 | +114% |
| yes | 1990 | 1979 | -10% | -1% | 1935 | -14% | -3% | 1816 | -17% | -4% | 10% of 1979 | +47126% |
