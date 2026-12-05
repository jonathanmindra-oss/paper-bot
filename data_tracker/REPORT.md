# Coin tracker

Updated 2026-12-05 03:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5101 (each once, at first sight)
- Scam filter: 3680 pass, 1421 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 845 | 837 | -6% | -8% | 809 | -33% | -36% | 656 | -45% | -61% | 34% of 841 | +69% |
| jup_trend | 2089 | 2083 | -10% | -1% | 2002 | -15% | -3% | 1889 | -17% | -5% | 11% of 2083 | +45549% |
| soltracker | 2298 | 2277 | -13% | -50% | 2173 | -23% | -59% | 1836 | -36% | -64% | 13% of 2280 | +125% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5101 | 5067 | -11% | -8% | 4855 | -20% | -35% | 4262 | -28% | -48% | 15% of 5074 | +18839% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1421 | 1411 | -5% | -2% | 1357 | -27% | -15% | 1222 | -29% | -26% | 17% of 1412 | +67176% |
| pass | 3680 | 3656 | -14% | -14% | 3498 | -18% | -40% | 3040 | -28% | -51% | 15% of 3662 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2899 | 2874 | -15% | -48% | 2746 | -26% | -59% | 2304 | -38% | -64% | 16% of 2878 | +112% |
| yes | 2202 | 2193 | -7% | -0% | 2109 | -13% | -3% | 1958 | -16% | -5% | 14% of 2196 | +43240% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2998 | 2970 | -12% | -40% | 2839 | -24% | -56% | 2359 | -37% | -62% | 19% of 2977 | +110% |
| yes | 2089 | 2083 | -10% | -1% | 2002 | -15% | -3% | 1889 | -17% | -5% | 11% of 2083 | +45549% |
