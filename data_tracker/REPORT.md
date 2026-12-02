# Coin tracker

Updated 2026-12-02 04:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2546 (each once, at first sight)
- Scam filter: 1768 pass, 778 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 306 | 296 | -21% | -28% | 270 | -41% | -52% | 147 | -51% | -68% | 29% of 298 | +61% |
| jup_trend | 1394 | 1381 | -7% | -0% | 1283 | -12% | -1% | 1011 | -9% | -0% | 6% of 1381 | +71042% |
| soltracker | 918 | 908 | -14% | -46% | 820 | -35% | -59% | 556 | -41% | -62% | 12% of 908 | +70% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2546 | 2513 | -10% | -3% | 2308 | -22% | -10% | 1678 | -22% | -12% | 10% of 2515 | +39522% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 778 | 766 | -2% | -0% | 721 | -16% | -2% | 558 | -17% | -2% | 13% of 766 | +126434% |
| pass | 1768 | 1747 | -14% | -6% | 1587 | -25% | -18% | 1120 | -25% | -24% | 9% of 1749 | +37% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1144 | 1131 | -18% | -49% | 1023 | -37% | -60% | 667 | -44% | -64% | 14% of 1132 | +70% |
| yes | 1402 | 1382 | -4% | -0% | 1285 | -10% | -1% | 1011 | -7% | -0% | 7% of 1383 | +70931% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1152 | 1132 | -14% | -44% | 1025 | -35% | -58% | 667 | -42% | -62% | 15% of 1134 | +69% |
| yes | 1394 | 1381 | -7% | -0% | 1283 | -12% | -1% | 1011 | -9% | -0% | 6% of 1381 | +71042% |
