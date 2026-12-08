# Coin tracker

Updated 2026-12-08 14:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7159 (each once, at first sight)
- Scam filter: 5237 pass, 1922 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2579 | 2571 | -12% | -1% | 2560 | -18% | -4% | 2435 | -21% | -8% | 13% of 2571 | +35636% |
| soltracker | 3513 | 3495 | -16% | -48% | 3429 | -29% | -59% | 3115 | -40% | -64% | 15% of 3498 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7159 | 7130 | -13% | -15% | 7053 | -25% | -43% | 6622 | -32% | -52% | 18% of 7137 | +12993% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1922 | 1914 | -6% | -3% | 1900 | -32% | -28% | 1806 | -32% | -46% | 21% of 1915 | +48015% |
| pass | 5237 | 5216 | -16% | -22% | 5153 | -22% | -46% | 4816 | -31% | -53% | 17% of 5222 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4464 | 4442 | -17% | -46% | 4372 | -30% | -58% | 4022 | -39% | -64% | 17% of 4446 | +100% |
| yes | 2695 | 2688 | -7% | -0% | 2681 | -16% | -3% | 2600 | -20% | -7% | 19% of 2691 | +34028% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4566 | 4545 | -14% | -38% | 4479 | -28% | -55% | 4173 | -38% | -61% | 20% of 4552 | +98% |
| yes | 2579 | 2571 | -12% | -1% | 2560 | -18% | -4% | 2435 | -21% | -8% | 13% of 2571 | +35636% |
