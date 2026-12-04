# Coin tracker

Updated 2026-12-04 20:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4834 (each once, at first sight)
- Scam filter: 3481 pass, 1353 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 813 | 801 | -6% | -9% | 748 | -33% | -36% | 611 | -47% | -65% | 34% of 805 | +71% |
| jup_trend | 1995 | 1983 | -10% | -1% | 1939 | -14% | -3% | 1820 | -17% | -4% | 10% of 1983 | +47029% |
| soltracker | 2155 | 2133 | -12% | -50% | 2011 | -20% | -59% | 1682 | -39% | -63% | 13% of 2136 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4834 | 4788 | -11% | -8% | 4575 | -19% | -32% | 3998 | -29% | -47% | 15% of 4795 | +19997% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1353 | 1344 | -5% | -2% | 1292 | -26% | -10% | 1170 | -28% | -22% | 17% of 1345 | +70605% |
| pass | 3481 | 3444 | -13% | -13% | 3283 | -16% | -38% | 2828 | -30% | -51% | 14% of 3450 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2727 | 2698 | -13% | -48% | 2536 | -24% | -59% | 2118 | -41% | -64% | 15% of 2702 | +117% |
| yes | 2107 | 2090 | -7% | -0% | 2039 | -12% | -2% | 1880 | -16% | -4% | 14% of 2093 | +44724% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2825 | 2791 | -11% | -40% | 2622 | -22% | -56% | 2164 | -40% | -63% | 18% of 2798 | +114% |
| yes | 1995 | 1983 | -10% | -1% | 1939 | -14% | -3% | 1820 | -17% | -4% | 10% of 1983 | +47029% |
