# Coin tracker

Updated 2026-12-08 11:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7104 (each once, at first sight)
- Scam filter: 5198 pass, 1906 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1232 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2566 | 2563 | -12% | -1% | 2548 | -18% | -4% | 2416 | -20% | -8% | 13% of 2563 | +35804% |
| soltracker | 3470 | 3457 | -16% | -48% | 3396 | -29% | -59% | 3102 | -40% | -64% | 15% of 3460 | +111% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7104 | 7084 | -13% | -15% | 7008 | -25% | -43% | 6584 | -31% | -52% | 18% of 7091 | +13076% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1906 | 1904 | -6% | -3% | 1887 | -32% | -28% | 1799 | -32% | -46% | 21% of 1905 | +48345% |
| pass | 5198 | 5180 | -16% | -22% | 5121 | -22% | -46% | 4785 | -31% | -53% | 17% of 5186 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4417 | 4402 | -17% | -46% | 4337 | -30% | -58% | 3998 | -39% | -64% | 17% of 4406 | +101% |
| yes | 2687 | 2682 | -7% | -0% | 2671 | -16% | -3% | 2586 | -20% | -7% | 19% of 2685 | +34155% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4524 | 4507 | -14% | -38% | 4446 | -28% | -55% | 4154 | -38% | -61% | 20% of 4514 | +98% |
| yes | 2566 | 2563 | -12% | -1% | 2548 | -18% | -4% | 2416 | -20% | -8% | 13% of 2563 | +35804% |
