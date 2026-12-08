# Coin tracker

Updated 2026-12-08 08:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7059 (each once, at first sight)
- Scam filter: 5158 pass, 1901 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1190 | -39% | -47% | 36% of 1242 | +63% |
| jup_trend | 2560 | 2553 | -12% | -1% | 2533 | -18% | -4% | 2402 | -20% | -8% | 13% of 2553 | +36015% |
| soltracker | 3431 | 3422 | -16% | -48% | 3346 | -29% | -59% | 3087 | -40% | -64% | 15% of 3425 | +112% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7059 | 7039 | -13% | -15% | 6944 | -24% | -42% | 6515 | -31% | -52% | 18% of 7046 | +13196% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1901 | 1898 | -6% | -3% | 1872 | -31% | -27% | 1782 | -32% | -45% | 20% of 1899 | +48732% |
| pass | 5158 | 5141 | -16% | -22% | 5072 | -22% | -46% | 4733 | -31% | -53% | 17% of 5147 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4375 | 4363 | -17% | -46% | 4281 | -30% | -58% | 3950 | -39% | -64% | 17% of 4367 | +101% |
| yes | 2684 | 2676 | -7% | -0% | 2663 | -16% | -3% | 2565 | -20% | -7% | 19% of 2679 | +34257% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4485 | 4472 | -14% | -38% | 4397 | -28% | -55% | 4099 | -38% | -61% | 20% of 4479 | +99% |
| yes | 2560 | 2553 | -12% | -1% | 2533 | -18% | -4% | 2402 | -20% | -8% | 13% of 2553 | +36015% |
