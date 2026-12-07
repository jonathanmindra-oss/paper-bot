# Coin tracker

Updated 2026-12-07 18:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6760 (each once, at first sight)
- Scam filter: 4921 pass, 1839 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1107 | -41% | -52% | 36% of 1242 | +63% |
| jup_trend | 2471 | 2463 | -11% | -1% | 2423 | -16% | -4% | 2307 | -19% | -7% | 13% of 2463 | +37647% |
| soltracker | 3215 | 3184 | -15% | -48% | 3102 | -28% | -60% | 2848 | -40% | -64% | 15% of 3187 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6760 | 6718 | -13% | -13% | 6597 | -24% | -41% | 6104 | -31% | -52% | 18% of 6725 | +13886% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1839 | 1826 | -5% | -2% | 1803 | -31% | -26% | 1698 | -32% | -41% | 20% of 1827 | +50593% |
| pass | 4921 | 4892 | -15% | -20% | 4794 | -21% | -44% | 4406 | -31% | -53% | 17% of 4898 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4129 | 4095 | -16% | -46% | 4004 | -29% | -58% | 3640 | -39% | -64% | 17% of 4099 | +104% |
| yes | 2631 | 2623 | -7% | -0% | 2593 | -15% | -3% | 2464 | -19% | -6% | 18% of 2626 | +35179% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4275 | 4241 | -13% | -38% | 4160 | -28% | -56% | 3783 | -39% | -62% | 20% of 4248 | +100% |
| yes | 2471 | 2463 | -11% | -1% | 2423 | -16% | -4% | 2307 | -19% | -7% | 13% of 2463 | +37647% |
