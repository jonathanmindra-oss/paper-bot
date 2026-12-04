# Coin tracker

Updated 2026-12-04 20:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4810 (each once, at first sight)
- Scam filter: 3462 pass, 1348 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 808 | 798 | -6% | -9% | 737 | -32% | -36% | 605 | -48% | -66% | 34% of 802 | +72% |
| jup_trend | 1986 | 1976 | -10% | -1% | 1934 | -14% | -3% | 1812 | -17% | -4% | 10% of 1976 | +47150% |
| soltracker | 2145 | 2119 | -12% | -50% | 2003 | -20% | -59% | 1666 | -39% | -63% | 13% of 2121 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4810 | 4765 | -11% | -8% | 4552 | -18% | -32% | 3968 | -29% | -46% | 15% of 4771 | +20098% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1348 | 1338 | -5% | -2% | 1285 | -26% | -10% | 1160 | -28% | -22% | 17% of 1338 | +70989% |
| pass | 3462 | 3427 | -13% | -13% | 3267 | -16% | -38% | 2808 | -30% | -51% | 14% of 3433 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2714 | 2680 | -13% | -48% | 2519 | -24% | -59% | 2096 | -41% | -64% | 15% of 2683 | +117% |
| yes | 2096 | 2085 | -7% | -0% | 2033 | -12% | -2% | 1872 | -16% | -4% | 14% of 2088 | +44856% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2810 | 2775 | -11% | -40% | 2604 | -22% | -56% | 2142 | -40% | -63% | 18% of 2781 | +115% |
| yes | 1986 | 1976 | -10% | -1% | 1934 | -14% | -3% | 1812 | -17% | -4% | 10% of 1976 | +47150% |
