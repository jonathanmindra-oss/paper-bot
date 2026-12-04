# Coin tracker

Updated 2026-12-04 19:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4794 (each once, at first sight)
- Scam filter: 3449 pass, 1345 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 804 | 797 | -6% | -9% | 731 | -32% | -36% | 603 | -48% | -66% | 34% of 801 | +72% |
| jup_trend | 1983 | 1973 | -10% | -1% | 1933 | -14% | -3% | 1807 | -17% | -4% | 10% of 1973 | +47174% |
| soltracker | 2136 | 2105 | -12% | -50% | 1999 | -20% | -59% | 1650 | -39% | -63% | 13% of 2107 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4794 | 4747 | -11% | -8% | 4541 | -18% | -32% | 3946 | -29% | -46% | 15% of 4753 | +20147% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1345 | 1335 | -5% | -2% | 1285 | -26% | -10% | 1155 | -28% | -21% | 17% of 1335 | +70989% |
| pass | 3449 | 3412 | -13% | -12% | 3256 | -16% | -38% | 2791 | -30% | -50% | 14% of 3418 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2701 | 2664 | -13% | -48% | 2510 | -24% | -59% | 2079 | -41% | -64% | 15% of 2667 | +118% |
| yes | 2093 | 2083 | -7% | -0% | 2031 | -12% | -2% | 1867 | -16% | -4% | 14% of 2086 | +44900% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2797 | 2760 | -11% | -40% | 2594 | -22% | -56% | 2125 | -40% | -63% | 18% of 2766 | +115% |
| yes | 1983 | 1973 | -10% | -1% | 1933 | -14% | -3% | 1807 | -17% | -4% | 10% of 1973 | +47174% |
