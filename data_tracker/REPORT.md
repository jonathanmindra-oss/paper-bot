# Coin tracker

Updated 2026-12-01 17:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2112 (each once, at first sight)
- Scam filter: 1437 pass, 675 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 231 | 224 | -22% | -24% | 191 | -47% | -57% | 96 | -51% | -67% | 30% of 226 | +55% |
| jup_trend | 1200 | 1180 | -6% | -0% | 1092 | -9% | -1% | 792 | -4% | +0% | 5% of 1180 | +83466% |
| soltracker | 740 | 715 | -22% | -47% | 633 | -35% | -59% | 338 | -34% | -62% | 12% of 715 | +73% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2112 | 2062 | -12% | -2% | 1875 | -21% | -6% | 1211 | -16% | -6% | 10% of 2064 | +48639% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 675 | 661 | -5% | -0% | 617 | -15% | -1% | 419 | -12% | -1% | 12% of 661 | +147738% |
| pass | 1437 | 1401 | -16% | -4% | 1258 | -23% | -12% | 792 | -18% | -11% | 8% of 1403 | +36% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 910 | 880 | -24% | -48% | 778 | -39% | -61% | 402 | -38% | -63% | 14% of 881 | +72% |
| yes | 1202 | 1182 | -4% | -0% | 1097 | -8% | -1% | 809 | -5% | +0% | 6% of 1183 | +83084% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 912 | 882 | -21% | -44% | 783 | -37% | -59% | 419 | -38% | -63% | 16% of 884 | +70% |
| yes | 1200 | 1180 | -6% | -0% | 1092 | -9% | -1% | 792 | -4% | +0% | 5% of 1180 | +83466% |
