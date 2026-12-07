# Coin tracker

Updated 2026-12-07 16:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6687 (each once, at first sight)
- Scam filter: 4863 pass, 1824 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1220 | -31% | -27% | 1084 | -40% | -51% | 35% of 1242 | +64% |
| jup_trend | 2447 | 2439 | -11% | -1% | 2411 | -16% | -4% | 2289 | -19% | -7% | 12% of 2439 | +37834% |
| soltracker | 3165 | 3140 | -15% | -48% | 3100 | -28% | -60% | 2808 | -40% | -64% | 15% of 3143 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6687 | 6650 | -12% | -12% | 6566 | -24% | -41% | 6029 | -31% | -52% | 18% of 6657 | +13952% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1824 | 1815 | -5% | -2% | 1790 | -31% | -26% | 1678 | -32% | -40% | 20% of 1816 | +50960% |
| pass | 4863 | 4835 | -15% | -19% | 4776 | -21% | -44% | 4351 | -30% | -53% | 17% of 4841 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4073 | 4046 | -16% | -46% | 3985 | -29% | -59% | 3584 | -39% | -64% | 17% of 4050 | +104% |
| yes | 2614 | 2604 | -7% | -0% | 2581 | -15% | -3% | 2445 | -19% | -6% | 18% of 2607 | +35343% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4226 | 4197 | -13% | -38% | 4141 | -28% | -56% | 3726 | -39% | -62% | 21% of 4204 | +101% |
| yes | 2447 | 2439 | -11% | -1% | 2411 | -16% | -4% | 2289 | -19% | -7% | 12% of 2439 | +37834% |
