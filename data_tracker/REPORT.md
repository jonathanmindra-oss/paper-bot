# Coin tracker

Updated 2026-12-08 00:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6918 (each once, at first sight)
- Scam filter: 5052 pass, 1866 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1130 | -41% | -51% | 36% of 1242 | +63% |
| jup_trend | 2523 | 2514 | -11% | -1% | 2470 | -17% | -4% | 2363 | -20% | -8% | 13% of 2514 | +36932% |
| soltracker | 3325 | 3302 | -15% | -48% | 3213 | -29% | -59% | 2956 | -40% | -64% | 15% of 3305 | +113% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6918 | 6883 | -13% | -14% | 6753 | -24% | -42% | 6286 | -32% | -52% | 18% of 6890 | +13567% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1866 | 1861 | -5% | -2% | 1838 | -31% | -27% | 1741 | -33% | -43% | 20% of 1862 | +49632% |
| pass | 5052 | 5022 | -15% | -21% | 4915 | -21% | -45% | 4545 | -31% | -54% | 17% of 5028 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4255 | 4230 | -16% | -46% | 4125 | -29% | -58% | 3778 | -39% | -64% | 17% of 4234 | +103% |
| yes | 2663 | 2653 | -7% | -0% | 2628 | -16% | -3% | 2508 | -20% | -7% | 19% of 2656 | +34712% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4381 | 4355 | -13% | -38% | 4269 | -28% | -56% | 3909 | -39% | -62% | 20% of 4362 | +100% |
| yes | 2523 | 2514 | -11% | -1% | 2470 | -17% | -4% | 2363 | -20% | -8% | 13% of 2514 | +36932% |
