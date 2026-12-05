# Coin tracker

Updated 2026-12-05 03:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5092 (each once, at first sight)
- Scam filter: 3675 pass, 1417 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 845 | 836 | -6% | -8% | 809 | -33% | -36% | 656 | -45% | -61% | 34% of 840 | +69% |
| jup_trend | 2088 | 2079 | -10% | -1% | 1998 | -15% | -3% | 1886 | -17% | -5% | 10% of 2079 | +45640% |
| soltracker | 2290 | 2277 | -13% | -50% | 2166 | -22% | -59% | 1836 | -36% | -64% | 13% of 2280 | +125% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5092 | 5062 | -11% | -8% | 4844 | -20% | -35% | 4259 | -28% | -48% | 15% of 5069 | +18882% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1417 | 1410 | -5% | -2% | 1354 | -27% | -15% | 1222 | -29% | -26% | 17% of 1411 | +67325% |
| pass | 3675 | 3652 | -14% | -14% | 3490 | -17% | -40% | 3037 | -28% | -51% | 15% of 3658 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2890 | 2871 | -15% | -48% | 2737 | -26% | -59% | 2303 | -38% | -64% | 16% of 2875 | +113% |
| yes | 2202 | 2191 | -7% | -0% | 2107 | -13% | -3% | 1956 | -16% | -5% | 14% of 2194 | +43281% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2990 | 2969 | -12% | -40% | 2832 | -24% | -56% | 2359 | -37% | -62% | 19% of 2976 | +110% |
| yes | 2088 | 2079 | -10% | -1% | 1998 | -15% | -3% | 1886 | -17% | -5% | 10% of 2079 | +45640% |
