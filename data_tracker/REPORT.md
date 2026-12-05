# Coin tracker

Updated 2026-12-05 03:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5085 (each once, at first sight)
- Scam filter: 3668 pass, 1417 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 841 | 832 | -6% | -8% | 809 | -33% | -36% | 654 | -45% | -61% | 34% of 836 | +69% |
| jup_trend | 2085 | 2076 | -10% | -1% | 1995 | -15% | -3% | 1882 | -17% | -5% | 10% of 2076 | +45709% |
| soltracker | 2290 | 2267 | -13% | -50% | 2153 | -22% | -59% | 1821 | -36% | -64% | 13% of 2270 | +126% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5085 | 5045 | -11% | -8% | 4828 | -20% | -34% | 4238 | -28% | -48% | 15% of 5052 | +18944% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1417 | 1407 | -5% | -2% | 1352 | -27% | -15% | 1219 | -29% | -24% | 16% of 1408 | +67424% |
| pass | 3668 | 3638 | -14% | -14% | 3476 | -17% | -40% | 3019 | -28% | -51% | 15% of 3644 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2888 | 2860 | -15% | -48% | 2724 | -25% | -59% | 2285 | -38% | -64% | 16% of 2864 | +113% |
| yes | 2197 | 2185 | -7% | -0% | 2104 | -13% | -3% | 1953 | -16% | -5% | 14% of 2188 | +43343% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2986 | 2955 | -12% | -41% | 2819 | -23% | -56% | 2342 | -37% | -62% | 19% of 2962 | +110% |
| yes | 2085 | 2076 | -10% | -1% | 1995 | -15% | -3% | 1882 | -17% | -5% | 10% of 2076 | +45709% |
