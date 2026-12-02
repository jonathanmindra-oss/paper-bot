# Coin tracker

Updated 2026-12-02 05:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2568 (each once, at first sight)
- Scam filter: 1786 pass, 782 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 312 | 304 | -21% | -28% | 274 | -41% | -53% | 151 | -50% | -68% | 29% of 306 | +61% |
| jup_trend | 1402 | 1394 | -7% | -0% | 1321 | -9% | -2% | 1028 | -9% | -0% | 6% of 1394 | +69007% |
| soltracker | 928 | 918 | -13% | -46% | 833 | -35% | -59% | 561 | -41% | -62% | 12% of 918 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2568 | 2544 | -10% | -3% | 2363 | -21% | -10% | 1703 | -22% | -12% | 11% of 2546 | +38607% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 782 | 778 | -2% | -0% | 729 | -16% | -2% | 564 | -17% | -2% | 13% of 778 | +125046% |
| pass | 1786 | 1766 | -14% | -6% | 1634 | -23% | -19% | 1139 | -25% | -23% | 9% of 1768 | +43% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1158 | 1143 | -17% | -48% | 1042 | -38% | -60% | 675 | -45% | -64% | 14% of 1144 | +69% |
| yes | 1410 | 1401 | -4% | -0% | 1321 | -7% | -1% | 1028 | -7% | -0% | 7% of 1402 | +69007% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1166 | 1150 | -14% | -43% | 1042 | -35% | -58% | 675 | -42% | -62% | 16% of 1152 | +68% |
| yes | 1402 | 1394 | -7% | -0% | 1321 | -9% | -2% | 1028 | -9% | -0% | 6% of 1394 | +69007% |
