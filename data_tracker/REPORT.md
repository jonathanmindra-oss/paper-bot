# Coin tracker

Updated 2026-12-05 02:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5071 (each once, at first sight)
- Scam filter: 3659 pass, 1412 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 840 | 831 | -6% | -8% | 807 | -33% | -35% | 652 | -45% | -61% | 34% of 835 | +69% |
| jup_trend | 2081 | 2074 | -10% | -1% | 1993 | -15% | -3% | 1877 | -17% | -5% | 10% of 2074 | +45755% |
| soltracker | 2280 | 2258 | -13% | -50% | 2153 | -22% | -59% | 1816 | -36% | -64% | 13% of 2261 | +126% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5071 | 5033 | -11% | -8% | 4824 | -20% | -34% | 4227 | -28% | -48% | 15% of 5040 | +18960% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1412 | 1406 | -5% | -2% | 1352 | -27% | -15% | 1216 | -29% | -25% | 16% of 1407 | +67424% |
| pass | 3659 | 3627 | -13% | -14% | 3472 | -17% | -40% | 3011 | -27% | -51% | 15% of 3633 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2876 | 2850 | -14% | -48% | 2723 | -25% | -59% | 2279 | -38% | -64% | 16% of 2854 | +113% |
| yes | 2195 | 2183 | -7% | -0% | 2101 | -13% | -2% | 1948 | -16% | -5% | 14% of 2186 | +43405% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2976 | 2945 | -12% | -40% | 2817 | -23% | -56% | 2336 | -37% | -62% | 19% of 2952 | +110% |
| yes | 2081 | 2074 | -10% | -1% | 1993 | -15% | -3% | 1877 | -17% | -5% | 10% of 2074 | +45755% |
