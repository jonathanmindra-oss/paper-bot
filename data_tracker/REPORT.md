# Coin tracker

Updated 2026-12-06 03:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5737 (each once, at first sight)
- Scam filter: 4150 pass, 1587 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 990 | 974 | -8% | -7% | 936 | -32% | -29% | 840 | -40% | -49% | 34% of 978 | +65% |
| jup_trend | 2241 | 2235 | -10% | -1% | 2206 | -16% | -3% | 2086 | -20% | -7% | 11% of 2235 | +41342% |
| soltracker | 2649 | 2629 | -15% | -49% | 2547 | -25% | -59% | 2288 | -38% | -64% | 14% of 2632 | +119% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5737 | 5696 | -12% | -10% | 5550 | -21% | -36% | 5083 | -30% | -51% | 16% of 5703 | +16489% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1587 | 1574 | -5% | -2% | 1530 | -28% | -16% | 1416 | -30% | -33% | 17% of 1575 | +59591% |
| pass | 4150 | 4122 | -15% | -17% | 4020 | -19% | -42% | 3667 | -30% | -52% | 16% of 4128 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3353 | 3324 | -16% | -47% | 3216 | -27% | -59% | 2886 | -39% | -64% | 17% of 3328 | +107% |
| yes | 2384 | 2372 | -7% | -0% | 2334 | -13% | -3% | 2197 | -18% | -6% | 15% of 2375 | +39076% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3482 | 3447 | -13% | -40% | 3330 | -25% | -56% | 2983 | -37% | -61% | 19% of 3454 | +104% |
| yes | 2241 | 2235 | -10% | -1% | 2206 | -16% | -3% | 2086 | -20% | -7% | 11% of 2235 | +41342% |
