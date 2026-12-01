# Coin tracker

Updated 2026-12-01 11:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1872 (each once, at first sight)
- Scam filter: 1256 pass, 616 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 191 | 181 | -24% | -28% | 149 | -47% | -60% | 62 | -50% | -66% | 29% of 183 | +55% |
| jup_trend | 1089 | 1083 | -4% | -0% | 1023 | -8% | -1% | 583 | -4% | +0% | 4% of 1083 | +89093% |
| soltracker | 633 | 622 | -20% | -44% | 561 | -34% | -59% | 198 | -29% | -61% | 12% of 622 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1872 | 1846 | -11% | -1% | 1696 | -19% | -6% | 833 | -13% | -4% | 9% of 1848 | +53766% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 616 | 609 | -4% | -0% | 562 | -14% | -1% | 300 | -9% | -0% | 11% of 609 | +162189% |
| pass | 1256 | 1237 | -14% | -3% | 1134 | -22% | -10% | 533 | -15% | -8% | 8% of 1239 | +32% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 775 | 758 | -23% | -47% | 674 | -38% | -60% | 237 | -33% | -63% | 14% of 759 | +66% |
| yes | 1097 | 1088 | -2% | -0% | 1022 | -7% | -1% | 596 | -5% | +0% | 6% of 1089 | +89180% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 783 | 763 | -21% | -43% | 673 | -36% | -59% | 250 | -33% | -62% | 16% of 765 | +66% |
| yes | 1089 | 1083 | -4% | -0% | 1023 | -8% | -1% | 583 | -4% | +0% | 4% of 1083 | +89093% |
