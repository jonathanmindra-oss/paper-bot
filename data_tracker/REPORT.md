# Coin tracker

Updated 2026-12-01 12:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1896 (each once, at first sight)
- Scam filter: 1269 pass, 627 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 197 | 189 | -25% | -33% | 153 | -46% | -55% | 70 | -52% | -68% | 29% of 191 | +56% |
| jup_trend | 1096 | 1087 | -4% | -0% | 1038 | -9% | -1% | 619 | -4% | +0% | 4% of 1087 | +87807% |
| soltracker | 644 | 627 | -20% | -44% | 568 | -34% | -59% | 213 | -30% | -62% | 12% of 627 | +67% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1896 | 1862 | -11% | -1% | 1722 | -20% | -6% | 890 | -14% | -4% | 9% of 1864 | +52955% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 627 | 614 | -4% | -0% | 568 | -14% | -1% | 322 | -10% | -1% | 12% of 614 | +160477% |
| pass | 1269 | 1248 | -15% | -4% | 1154 | -22% | -10% | 568 | -16% | -9% | 8% of 1250 | +32% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 793 | 768 | -23% | -47% | 686 | -38% | -60% | 256 | -34% | -63% | 14% of 769 | +67% |
| yes | 1103 | 1094 | -2% | -0% | 1036 | -7% | -1% | 634 | -6% | +0% | 6% of 1095 | +87975% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 800 | 775 | -21% | -43% | 684 | -36% | -58% | 271 | -35% | -63% | 16% of 777 | +65% |
| yes | 1096 | 1087 | -4% | -0% | 1038 | -9% | -1% | 619 | -4% | +0% | 4% of 1087 | +87807% |
