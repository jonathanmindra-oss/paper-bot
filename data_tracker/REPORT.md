# Coin tracker

Updated 2026-12-05 04:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5108 (each once, at first sight)
- Scam filter: 3685 pass, 1423 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 845 | 840 | -6% | -7% | 813 | -33% | -35% | 659 | -45% | -61% | 34% of 844 | +69% |
| jup_trend | 2090 | 2086 | -10% | -1% | 2013 | -15% | -3% | 1892 | -17% | -5% | 11% of 2086 | +45301% |
| soltracker | 2304 | 2287 | -13% | -50% | 2186 | -23% | -59% | 1848 | -36% | -64% | 13% of 2290 | +125% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5108 | 5082 | -11% | -8% | 4883 | -20% | -35% | 4279 | -28% | -48% | 15% of 5089 | +18732% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1423 | 1416 | -5% | -2% | 1361 | -27% | -15% | 1226 | -29% | -25% | 17% of 1417 | +66979% |
| pass | 3685 | 3666 | -13% | -14% | 3522 | -18% | -40% | 3053 | -28% | -51% | 15% of 3672 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2906 | 2885 | -14% | -48% | 2762 | -26% | -59% | 2318 | -38% | -64% | 16% of 2889 | +112% |
| yes | 2202 | 2197 | -7% | -0% | 2121 | -13% | -3% | 1961 | -16% | -5% | 15% of 2200 | +42996% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3004 | 2982 | -12% | -40% | 2856 | -24% | -56% | 2373 | -37% | -62% | 19% of 2989 | +110% |
| yes | 2090 | 2086 | -10% | -1% | 2013 | -15% | -3% | 1892 | -17% | -5% | 11% of 2086 | +45301% |
