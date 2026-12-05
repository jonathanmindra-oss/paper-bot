# Coin tracker

Updated 2026-12-05 04:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5107 (each once, at first sight)
- Scam filter: 3684 pass, 1423 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 845 | 839 | -6% | -8% | 810 | -33% | -36% | 657 | -45% | -61% | 34% of 843 | +69% |
| jup_trend | 2089 | 2085 | -10% | -1% | 2005 | -15% | -3% | 1892 | -17% | -5% | 11% of 2085 | +45481% |
| soltracker | 2304 | 2287 | -13% | -50% | 2173 | -23% | -59% | 1848 | -36% | -64% | 13% of 2290 | +125% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5107 | 5080 | -11% | -8% | 4859 | -20% | -35% | 4277 | -28% | -48% | 15% of 5087 | +18824% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1423 | 1416 | -5% | -2% | 1359 | -27% | -15% | 1226 | -29% | -25% | 17% of 1417 | +67078% |
| pass | 3684 | 3664 | -13% | -14% | 3500 | -18% | -41% | 3051 | -28% | -51% | 15% of 3670 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2905 | 2885 | -14% | -48% | 2748 | -26% | -59% | 2316 | -39% | -64% | 16% of 2889 | +112% |
| yes | 2202 | 2195 | -7% | -0% | 2111 | -13% | -3% | 1961 | -16% | -5% | 15% of 2198 | +43199% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3004 | 2981 | -12% | -40% | 2840 | -24% | -56% | 2371 | -37% | -62% | 19% of 2988 | +110% |
| yes | 2089 | 2085 | -10% | -1% | 2005 | -15% | -3% | 1892 | -17% | -5% | 11% of 2085 | +45481% |
