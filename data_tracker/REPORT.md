# Coin tracker

Updated 2026-12-02 06:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2568 (each once, at first sight)
- Scam filter: 1786 pass, 782 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 312 | 306 | -21% | -28% | 274 | -41% | -53% | 151 | -50% | -68% | 30% of 308 | +61% |
| jup_trend | 1402 | 1395 | -7% | -0% | 1322 | -9% | -2% | 1031 | -9% | -0% | 6% of 1395 | +68955% |
| soltracker | 928 | 918 | -13% | -46% | 833 | -35% | -59% | 568 | -41% | -62% | 12% of 918 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2568 | 2546 | -10% | -3% | 2364 | -21% | -10% | 1713 | -22% | -12% | 11% of 2548 | +38591% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 782 | 778 | -2% | -0% | 730 | -16% | -2% | 566 | -17% | -2% | 13% of 778 | +124875% |
| pass | 1786 | 1768 | -14% | -6% | 1634 | -23% | -19% | 1147 | -25% | -24% | 9% of 1770 | +43% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1158 | 1144 | -17% | -48% | 1042 | -38% | -60% | 683 | -45% | -64% | 14% of 1145 | +69% |
| yes | 1410 | 1402 | -5% | -0% | 1322 | -7% | -1% | 1030 | -7% | -0% | 7% of 1403 | +68955% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1166 | 1151 | -14% | -43% | 1042 | -35% | -58% | 682 | -42% | -62% | 16% of 1153 | +68% |
| yes | 1402 | 1395 | -7% | -0% | 1322 | -9% | -2% | 1031 | -9% | -0% | 6% of 1395 | +68955% |
