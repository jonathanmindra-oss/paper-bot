# Coin tracker

Updated 2026-12-07 17:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6725 (each once, at first sight)
- Scam filter: 4898 pass, 1827 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1236 | -32% | -27% | 1098 | -41% | -51% | 36% of 1242 | +63% |
| jup_trend | 2463 | 2453 | -11% | -1% | 2419 | -16% | -4% | 2298 | -19% | -7% | 13% of 2453 | +37709% |
| soltracker | 3187 | 3162 | -15% | -48% | 3102 | -28% | -60% | 2831 | -40% | -64% | 15% of 3165 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6725 | 6686 | -12% | -13% | 6591 | -24% | -41% | 6070 | -31% | -52% | 18% of 6693 | +13899% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1827 | 1823 | -5% | -2% | 1801 | -31% | -26% | 1686 | -32% | -40% | 20% of 1824 | +50649% |
| pass | 4898 | 4863 | -15% | -19% | 4790 | -21% | -44% | 4384 | -30% | -53% | 17% of 4869 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4099 | 4070 | -16% | -46% | 4002 | -29% | -58% | 3617 | -39% | -64% | 17% of 4074 | +104% |
| yes | 2626 | 2616 | -7% | -0% | 2589 | -15% | -3% | 2453 | -19% | -6% | 18% of 2619 | +35234% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4248 | 4219 | -13% | -38% | 4158 | -28% | -56% | 3758 | -39% | -62% | 21% of 4226 | +100% |
| yes | 2463 | 2453 | -11% | -1% | 2419 | -16% | -4% | 2298 | -19% | -7% | 13% of 2453 | +37709% |
