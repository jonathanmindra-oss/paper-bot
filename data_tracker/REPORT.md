# Coin tracker

Updated 2026-12-05 03:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5089 (each once, at first sight)
- Scam filter: 3672 pass, 1417 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 844 | 833 | -6% | -8% | 809 | -33% | -36% | 656 | -45% | -61% | 34% of 837 | +69% |
| jup_trend | 2086 | 2078 | -10% | -1% | 1996 | -15% | -3% | 1886 | -17% | -5% | 10% of 2078 | +45686% |
| soltracker | 2290 | 2267 | -13% | -50% | 2166 | -22% | -59% | 1821 | -36% | -64% | 13% of 2270 | +125% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5089 | 5048 | -11% | -8% | 4842 | -20% | -34% | 4244 | -28% | -48% | 15% of 5055 | +18890% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1417 | 1407 | -5% | -2% | 1354 | -27% | -15% | 1220 | -29% | -25% | 17% of 1408 | +67325% |
| pass | 3672 | 3641 | -14% | -14% | 3488 | -17% | -40% | 3024 | -28% | -51% | 15% of 3647 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2889 | 2861 | -15% | -48% | 2737 | -26% | -59% | 2288 | -38% | -64% | 16% of 2865 | +113% |
| yes | 2200 | 2187 | -7% | -0% | 2105 | -13% | -3% | 1956 | -16% | -5% | 14% of 2190 | +43322% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2989 | 2956 | -12% | -41% | 2832 | -24% | -56% | 2344 | -37% | -62% | 19% of 2963 | +110% |
| yes | 2086 | 2078 | -10% | -1% | 1996 | -15% | -3% | 1886 | -17% | -5% | 10% of 2078 | +45686% |
