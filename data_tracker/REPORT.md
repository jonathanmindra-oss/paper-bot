# Coin tracker

Updated 2026-12-07 19:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6779 (each once, at first sight)
- Scam filter: 4938 pass, 1841 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1112 | -41% | -52% | 36% of 1242 | +63% |
| jup_trend | 2474 | 2470 | -11% | -1% | 2426 | -17% | -4% | 2318 | -19% | -7% | 13% of 2470 | +37600% |
| soltracker | 3231 | 3212 | -15% | -48% | 3106 | -28% | -60% | 2865 | -40% | -64% | 15% of 3215 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6779 | 6752 | -13% | -13% | 6604 | -24% | -41% | 6134 | -31% | -52% | 18% of 6759 | +13872% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1841 | 1838 | -5% | -2% | 1803 | -31% | -26% | 1708 | -32% | -41% | 20% of 1839 | +50593% |
| pass | 4938 | 4914 | -15% | -20% | 4801 | -21% | -44% | 4426 | -31% | -53% | 17% of 4920 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4145 | 4124 | -16% | -46% | 4010 | -29% | -58% | 3662 | -39% | -64% | 17% of 4128 | +104% |
| yes | 2634 | 2628 | -7% | -0% | 2594 | -15% | -3% | 2472 | -19% | -6% | 18% of 2631 | +35166% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4291 | 4268 | -13% | -38% | 4164 | -28% | -56% | 3802 | -39% | -62% | 20% of 4275 | +100% |
| yes | 2474 | 2470 | -11% | -1% | 2426 | -17% | -4% | 2318 | -19% | -7% | 13% of 2470 | +37600% |
