# Coin tracker

Updated 2026-12-04 19:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4806 (each once, at first sight)
- Scam filter: 3458 pass, 1348 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 805 | 798 | -6% | -9% | 735 | -33% | -36% | 605 | -48% | -66% | 34% of 802 | +72% |
| jup_trend | 1985 | 1976 | -10% | -1% | 1933 | -14% | -3% | 1810 | -17% | -4% | 10% of 1976 | +47174% |
| soltracker | 2145 | 2119 | -12% | -50% | 1999 | -20% | -59% | 1650 | -39% | -63% | 13% of 2121 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4806 | 4765 | -11% | -8% | 4545 | -18% | -32% | 3951 | -29% | -46% | 15% of 4771 | +20129% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1348 | 1338 | -5% | -2% | 1285 | -26% | -10% | 1156 | -28% | -21% | 17% of 1338 | +70989% |
| pass | 3458 | 3427 | -13% | -13% | 3260 | -16% | -38% | 2795 | -30% | -50% | 14% of 3433 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2711 | 2680 | -13% | -48% | 2513 | -24% | -59% | 2080 | -41% | -64% | 15% of 2683 | +118% |
| yes | 2095 | 2085 | -7% | -0% | 2032 | -12% | -2% | 1871 | -16% | -4% | 14% of 2088 | +44878% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2807 | 2775 | -11% | -40% | 2598 | -22% | -56% | 2127 | -40% | -63% | 18% of 2781 | +115% |
| yes | 1985 | 1976 | -10% | -1% | 1933 | -14% | -3% | 1810 | -17% | -4% | 10% of 1976 | +47174% |
