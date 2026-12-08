# Coin tracker

Updated 2026-12-08 00:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6904 (each once, at first sight)
- Scam filter: 5040 pass, 1864 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1128 | -41% | -51% | 36% of 1242 | +63% |
| jup_trend | 2517 | 2507 | -11% | -1% | 2467 | -17% | -4% | 2360 | -20% | -7% | 13% of 2507 | +36977% |
| soltracker | 3316 | 3288 | -15% | -48% | 3200 | -29% | -59% | 2947 | -40% | -64% | 15% of 3291 | +113% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6904 | 6863 | -13% | -14% | 6737 | -24% | -42% | 6272 | -31% | -52% | 18% of 6870 | +13599% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1864 | 1855 | -5% | -2% | 1832 | -31% | -27% | 1738 | -33% | -43% | 20% of 1856 | +49794% |
| pass | 5040 | 5008 | -15% | -20% | 4905 | -21% | -45% | 4534 | -31% | -54% | 17% of 5014 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4245 | 4215 | -16% | -46% | 4111 | -29% | -58% | 3768 | -39% | -64% | 17% of 4219 | +102% |
| yes | 2659 | 2648 | -7% | -0% | 2626 | -16% | -3% | 2504 | -20% | -7% | 19% of 2651 | +34739% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4373 | 4342 | -14% | -38% | 4256 | -28% | -56% | 3898 | -39% | -62% | 20% of 4349 | +99% |
| yes | 2517 | 2507 | -11% | -1% | 2467 | -17% | -4% | 2360 | -20% | -7% | 13% of 2507 | +36977% |
