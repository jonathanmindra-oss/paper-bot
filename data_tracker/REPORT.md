# Coin tracker

Updated 2026-12-02 13:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2764 (each once, at first sight)
- Scam filter: 1920 pass, 844 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 343 | 331 | -22% | -27% | 311 | -42% | -56% | 197 | -52% | -68% | 32% of 333 | +62% |
| jup_trend | 1450 | 1443 | -7% | -0% | 1410 | -10% | -2% | 1107 | -9% | -0% | 7% of 1443 | +64654% |
| soltracker | 1052 | 1021 | -14% | -46% | 941 | -33% | -58% | 648 | -38% | -62% | 12% of 1021 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2764 | 2716 | -10% | -3% | 2588 | -20% | -11% | 1911 | -22% | -15% | 11% of 2718 | +35268% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 844 | 830 | -3% | -0% | 789 | -16% | -2% | 630 | -18% | -3% | 14% of 830 | +115558% |
| pass | 1920 | 1886 | -14% | -6% | 1799 | -22% | -20% | 1281 | -24% | -27% | 10% of 1888 | +54% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1302 | 1264 | -17% | -48% | 1170 | -36% | -60% | 799 | -42% | -64% | 15% of 1265 | +95% |
| yes | 1462 | 1452 | -4% | -0% | 1418 | -7% | -1% | 1112 | -7% | -0% | 8% of 1453 | +64289% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1314 | 1273 | -15% | -43% | 1178 | -33% | -57% | 804 | -40% | -63% | 16% of 1275 | +95% |
| yes | 1450 | 1443 | -7% | -0% | 1410 | -10% | -2% | 1107 | -9% | -0% | 7% of 1443 | +64654% |
