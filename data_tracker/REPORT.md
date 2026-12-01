# Coin tracker

Updated 2026-12-01 12:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1892 (each once, at first sight)
- Scam filter: 1267 pass, 625 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 194 | 188 | -25% | -34% | 151 | -46% | -55% | 68 | -52% | -68% | 29% of 190 | +54% |
| jup_trend | 1095 | 1087 | -4% | -0% | 1031 | -9% | -1% | 609 | -4% | +0% | 4% of 1087 | +88403% |
| soltracker | 644 | 627 | -20% | -44% | 568 | -34% | -59% | 213 | -30% | -62% | 12% of 627 | +67% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1892 | 1861 | -11% | -1% | 1713 | -20% | -6% | 879 | -14% | -5% | 9% of 1863 | +53233% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 625 | 613 | -4% | -0% | 566 | -14% | -1% | 319 | -10% | -1% | 12% of 613 | +161043% |
| pass | 1267 | 1248 | -15% | -4% | 1147 | -22% | -10% | 560 | -16% | -9% | 8% of 1250 | +32% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 791 | 768 | -23% | -47% | 683 | -38% | -60% | 254 | -34% | -63% | 14% of 769 | +66% |
| yes | 1101 | 1093 | -2% | -0% | 1030 | -7% | -1% | 625 | -6% | +0% | 6% of 1094 | +88488% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 797 | 774 | -21% | -43% | 682 | -36% | -58% | 270 | -35% | -63% | 16% of 776 | +65% |
| yes | 1095 | 1087 | -4% | -0% | 1031 | -9% | -1% | 609 | -4% | +0% | 4% of 1087 | +88403% |
