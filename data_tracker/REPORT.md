# Coin tracker

Updated 2026-12-05 04:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5118 (each once, at first sight)
- Scam filter: 3694 pass, 1424 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 845 | 841 | -6% | -7% | 815 | -33% | -35% | 664 | -45% | -60% | 34% of 845 | +69% |
| jup_trend | 2092 | 2089 | -10% | -1% | 2016 | -15% | -3% | 1897 | -17% | -5% | 11% of 2089 | +45233% |
| soltracker | 2312 | 2295 | -13% | -50% | 2199 | -23% | -59% | 1854 | -36% | -64% | 14% of 2298 | +124% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5118 | 5094 | -11% | -8% | 4901 | -20% | -35% | 4295 | -28% | -48% | 15% of 5101 | +18663% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1424 | 1420 | -5% | -2% | 1365 | -27% | -15% | 1231 | -29% | -26% | 17% of 1421 | +66783% |
| pass | 3694 | 3674 | -14% | -14% | 3536 | -18% | -41% | 3064 | -28% | -51% | 15% of 3680 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2915 | 2895 | -14% | -48% | 2776 | -26% | -59% | 2326 | -39% | -64% | 16% of 2899 | +112% |
| yes | 2203 | 2199 | -7% | -0% | 2125 | -13% | -3% | 1969 | -16% | -5% | 15% of 2202 | +42915% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3012 | 2991 | -12% | -40% | 2871 | -24% | -56% | 2384 | -37% | -62% | 19% of 2998 | +109% |
| yes | 2092 | 2089 | -10% | -1% | 2016 | -15% | -3% | 1897 | -17% | -5% | 11% of 2089 | +45233% |
