# Coin tracker

Updated 2026-12-04 19:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4795 (each once, at first sight)
- Scam filter: 3450 pass, 1345 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 805 | 797 | -6% | -9% | 733 | -33% | -36% | 604 | -48% | -66% | 34% of 801 | +72% |
| jup_trend | 1983 | 1975 | -10% | -1% | 1933 | -14% | -3% | 1809 | -17% | -4% | 10% of 1975 | +47174% |
| soltracker | 2136 | 2105 | -12% | -50% | 1999 | -20% | -59% | 1650 | -39% | -63% | 13% of 2107 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4795 | 4749 | -11% | -8% | 4543 | -18% | -32% | 3949 | -29% | -46% | 15% of 4755 | +20138% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1345 | 1335 | -5% | -2% | 1285 | -26% | -10% | 1156 | -28% | -21% | 17% of 1335 | +70989% |
| pass | 3450 | 3414 | -13% | -12% | 3258 | -16% | -38% | 2793 | -30% | -50% | 14% of 3420 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2702 | 2665 | -13% | -48% | 2512 | -24% | -59% | 2080 | -41% | -64% | 15% of 2668 | +118% |
| yes | 2093 | 2084 | -7% | -0% | 2031 | -12% | -2% | 1869 | -16% | -4% | 14% of 2087 | +44900% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2798 | 2760 | -11% | -40% | 2596 | -22% | -56% | 2126 | -40% | -63% | 18% of 2766 | +115% |
| yes | 1983 | 1975 | -10% | -1% | 1933 | -14% | -3% | 1809 | -17% | -4% | 10% of 1975 | +47174% |
