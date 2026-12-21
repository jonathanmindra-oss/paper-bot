# Coin tracker

Updated 2026-12-21 09:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14740 (each once, at first sight)
- Scam filter: 10359 pass, 4381 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4133 | 4132 | -16% | -4% | 4112 | -27% | -18% | 4037 | -32% | -30% | 20% of 4132 | +22216% |
| soltracker | 9624 | 9596 | -18% | -51% | 9516 | -30% | -60% | 9118 | -32% | -64% | 16% of 9603 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14740 | 14707 | -17% | -39% | 14610 | -29% | -56% | 14141 | -32% | -61% | 18% of 14718 | +6326% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4381 | 4369 | -11% | -31% | 4330 | -37% | -60% | 4165 | -38% | -65% | 23% of 4373 | +21134% |
| pass | 10359 | 10338 | -19% | -41% | 10280 | -26% | -55% | 9976 | -30% | -60% | 16% of 10345 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10968 | 10939 | -19% | -51% | 10855 | -31% | -61% | 10433 | -34% | -65% | 17% of 10947 | +104% |
| yes | 3772 | 3768 | -10% | -1% | 3755 | -22% | -7% | 3708 | -27% | -14% | 23% of 3771 | +24318% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10581 | 10549 | -17% | -48% | 10472 | -29% | -59% | 10078 | -32% | -63% | 18% of 10560 | +104% |
| yes | 4133 | 4132 | -16% | -4% | 4112 | -27% | -18% | 4037 | -32% | -30% | 20% of 4132 | +22216% |
