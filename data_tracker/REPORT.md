# Coin tracker

Updated 2026-12-07 20:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6794 (each once, at first sight)
- Scam filter: 4950 pass, 1844 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1113 | -41% | -52% | 36% of 1242 | +63% |
| jup_trend | 2480 | 2473 | -10% | -1% | 2435 | -17% | -4% | 2323 | -19% | -7% | 13% of 2473 | +37462% |
| soltracker | 3240 | 3220 | -15% | -48% | 3115 | -28% | -59% | 2878 | -40% | -64% | 15% of 3223 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6794 | 6763 | -12% | -13% | 6622 | -24% | -41% | 6153 | -31% | -52% | 18% of 6770 | +13834% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1844 | 1839 | -5% | -2% | 1806 | -31% | -26% | 1718 | -33% | -42% | 20% of 1840 | +50509% |
| pass | 4950 | 4924 | -15% | -20% | 4816 | -21% | -44% | 4435 | -31% | -53% | 17% of 4930 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4156 | 4133 | -16% | -46% | 4022 | -29% | -58% | 3678 | -39% | -64% | 17% of 4137 | +104% |
| yes | 2638 | 2630 | -7% | -0% | 2600 | -15% | -3% | 2475 | -19% | -6% | 18% of 2633 | +35085% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4300 | 4276 | -13% | -38% | 4173 | -28% | -56% | 3816 | -39% | -62% | 20% of 4283 | +100% |
| yes | 2480 | 2473 | -10% | -1% | 2435 | -17% | -4% | 2323 | -19% | -7% | 13% of 2473 | +37462% |
