# Coin tracker

Updated 2026-12-01 16:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2064 (each once, at first sight)
- Scam filter: 1403 pass, 661 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 226 | 217 | -23% | -25% | 185 | -46% | -57% | 93 | -52% | -68% | 30% of 219 | +56% |
| jup_trend | 1180 | 1166 | -5% | -0% | 1084 | -9% | -1% | 777 | -4% | +0% | 5% of 1166 | +84082% |
| soltracker | 715 | 704 | -22% | -46% | 622 | -35% | -59% | 305 | -35% | -61% | 12% of 704 | +74% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2064 | 2031 | -12% | -2% | 1851 | -20% | -6% | 1160 | -15% | -5% | 9% of 2033 | +49270% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 661 | 654 | -5% | -0% | 611 | -15% | -1% | 405 | -11% | -1% | 12% of 654 | +149188% |
| pass | 1403 | 1377 | -16% | -4% | 1240 | -23% | -12% | 755 | -17% | -9% | 8% of 1379 | +36% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 881 | 862 | -24% | -48% | 761 | -38% | -60% | 364 | -38% | -62% | 14% of 863 | +73% |
| yes | 1183 | 1169 | -3% | -0% | 1090 | -8% | -1% | 796 | -5% | +0% | 6% of 1170 | +83617% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 884 | 865 | -21% | -43% | 767 | -36% | -58% | 383 | -39% | -63% | 16% of 867 | +70% |
| yes | 1180 | 1166 | -5% | -0% | 1084 | -9% | -1% | 777 | -4% | +0% | 5% of 1166 | +84082% |
