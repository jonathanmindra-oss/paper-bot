# Coin tracker

Updated 2026-12-05 01:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5037 (each once, at first sight)
- Scam filter: 3630 pass, 1407 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 833 | 825 | -6% | -9% | 798 | -33% | -36% | 642 | -46% | -63% | 34% of 829 | +70% |
| jup_trend | 2073 | 2065 | -11% | -1% | 1978 | -15% | -3% | 1863 | -17% | -5% | 10% of 2065 | +46102% |
| soltracker | 2261 | 2231 | -13% | -50% | 2120 | -22% | -59% | 1797 | -35% | -64% | 13% of 2234 | +127% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5037 | 4992 | -11% | -8% | 4768 | -20% | -34% | 4184 | -28% | -48% | 15% of 4999 | +19186% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1407 | 1398 | -5% | -2% | 1338 | -27% | -13% | 1209 | -29% | -24% | 17% of 1399 | +68180% |
| pass | 3630 | 3594 | -14% | -14% | 3430 | -17% | -39% | 2975 | -27% | -51% | 15% of 3600 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2852 | 2817 | -14% | -48% | 2683 | -25% | -59% | 2254 | -38% | -65% | 16% of 2821 | +114% |
| yes | 2185 | 2175 | -7% | -0% | 2085 | -13% | -2% | 1930 | -16% | -5% | 14% of 2178 | +43738% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2950 | 2913 | -12% | -40% | 2776 | -23% | -56% | 2307 | -37% | -63% | 19% of 2920 | +111% |
| yes | 2073 | 2065 | -11% | -1% | 1978 | -15% | -3% | 1863 | -17% | -5% | 10% of 2065 | +46102% |
