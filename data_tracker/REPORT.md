# Coin tracker

Updated 2026-12-08 03:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6980 (each once, at first sight)
- Scam filter: 5097 pass, 1883 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1142 | -40% | -50% | 36% of 1242 | +63% |
| jup_trend | 2538 | 2534 | -11% | -1% | 2490 | -17% | -4% | 2382 | -20% | -8% | 13% of 2534 | +36636% |
| soltracker | 3373 | 3348 | -15% | -48% | 3255 | -29% | -59% | 3015 | -40% | -64% | 15% of 3351 | +113% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6980 | 6947 | -13% | -15% | 6815 | -24% | -42% | 6376 | -32% | -53% | 18% of 6954 | +13445% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1883 | 1873 | -5% | -2% | 1847 | -31% | -27% | 1762 | -33% | -44% | 20% of 1874 | +49390% |
| pass | 5097 | 5074 | -16% | -21% | 4968 | -21% | -45% | 4614 | -31% | -54% | 17% of 5080 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4310 | 4283 | -16% | -46% | 4178 | -29% | -58% | 3845 | -40% | -64% | 17% of 4287 | +103% |
| yes | 2670 | 2664 | -7% | -0% | 2637 | -16% | -3% | 2531 | -20% | -7% | 19% of 2667 | +34595% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4428 | 4399 | -14% | -38% | 4311 | -28% | -55% | 3980 | -39% | -61% | 20% of 4406 | +100% |
| yes | 2538 | 2534 | -11% | -1% | 2490 | -17% | -4% | 2382 | -20% | -8% | 13% of 2534 | +36636% |
