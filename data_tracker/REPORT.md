# Coin tracker

Updated 2026-12-05 02:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5074 (each once, at first sight)
- Scam filter: 3662 pass, 1412 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 841 | 832 | -6% | -8% | 809 | -33% | -36% | 654 | -45% | -61% | 34% of 836 | +69% |
| jup_trend | 2083 | 2074 | -10% | -1% | 1994 | -15% | -3% | 1881 | -17% | -5% | 10% of 2074 | +45732% |
| soltracker | 2280 | 2258 | -13% | -50% | 2153 | -22% | -59% | 1816 | -36% | -64% | 13% of 2261 | +126% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5074 | 5034 | -11% | -8% | 4827 | -20% | -34% | 4233 | -28% | -48% | 15% of 5041 | +18948% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1412 | 1406 | -5% | -2% | 1352 | -27% | -15% | 1219 | -29% | -24% | 16% of 1407 | +67424% |
| pass | 3662 | 3628 | -13% | -14% | 3475 | -17% | -40% | 3014 | -27% | -51% | 15% of 3634 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2878 | 2851 | -14% | -48% | 2724 | -25% | -59% | 2280 | -38% | -64% | 16% of 2855 | +113% |
| yes | 2196 | 2183 | -7% | -0% | 2103 | -13% | -3% | 1953 | -16% | -5% | 14% of 2186 | +43364% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2977 | 2946 | -12% | -40% | 2819 | -23% | -56% | 2338 | -37% | -62% | 19% of 2953 | +110% |
| yes | 2083 | 2074 | -10% | -1% | 1994 | -15% | -3% | 1881 | -17% | -5% | 10% of 2074 | +45732% |
