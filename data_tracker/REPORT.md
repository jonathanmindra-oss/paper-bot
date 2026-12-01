# Coin tracker

Updated 2026-12-01 12:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1895 (each once, at first sight)
- Scam filter: 1268 pass, 627 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 196 | 188 | -25% | -34% | 151 | -46% | -55% | 70 | -52% | -68% | 29% of 190 | +54% |
| jup_trend | 1096 | 1087 | -4% | -0% | 1034 | -9% | -1% | 614 | -4% | +0% | 4% of 1087 | +88146% |
| soltracker | 644 | 627 | -20% | -44% | 568 | -34% | -59% | 213 | -30% | -62% | 12% of 627 | +67% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1895 | 1861 | -11% | -1% | 1716 | -20% | -6% | 885 | -14% | -5% | 9% of 1863 | +53140% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 627 | 613 | -4% | -0% | 567 | -14% | -1% | 322 | -10% | -1% | 12% of 613 | +160759% |
| pass | 1268 | 1248 | -15% | -4% | 1149 | -22% | -10% | 563 | -16% | -9% | 8% of 1250 | +32% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 793 | 768 | -23% | -47% | 684 | -38% | -60% | 255 | -34% | -63% | 14% of 769 | +66% |
| yes | 1102 | 1093 | -2% | -0% | 1032 | -7% | -1% | 630 | -6% | +0% | 6% of 1094 | +88316% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 799 | 774 | -21% | -43% | 682 | -36% | -58% | 271 | -35% | -63% | 16% of 776 | +65% |
| yes | 1096 | 1087 | -4% | -0% | 1034 | -9% | -1% | 614 | -4% | +0% | 4% of 1087 | +88146% |
