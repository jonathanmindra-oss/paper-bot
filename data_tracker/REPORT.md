# Coin tracker

Updated 2026-12-02 08:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2618 (each once, at first sight)
- Scam filter: 1821 pass, 797 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 318 | 311 | -21% | -28% | 286 | -42% | -56% | 167 | -50% | -66% | 30% of 313 | +59% |
| jup_trend | 1418 | 1412 | -7% | -0% | 1355 | -10% | -2% | 1066 | -8% | -0% | 6% of 1412 | +67276% |
| soltracker | 956 | 941 | -13% | -46% | 882 | -33% | -58% | 596 | -36% | -62% | 12% of 941 | +86% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2618 | 2590 | -10% | -3% | 2452 | -20% | -11% | 1792 | -20% | -12% | 11% of 2592 | +37214% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 797 | 789 | -2% | -0% | 749 | -16% | -2% | 591 | -17% | -2% | 13% of 789 | +121720% |
| pass | 1821 | 1801 | -14% | -6% | 1703 | -22% | -19% | 1201 | -22% | -24% | 10% of 1803 | +47% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1189 | 1171 | -17% | -48% | 1098 | -36% | -60% | 726 | -40% | -64% | 15% of 1172 | +82% |
| yes | 1429 | 1419 | -4% | -0% | 1354 | -7% | -1% | 1066 | -7% | -0% | 7% of 1420 | +67325% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1200 | 1178 | -14% | -43% | 1097 | -34% | -58% | 726 | -38% | -62% | 16% of 1180 | +81% |
| yes | 1418 | 1412 | -7% | -0% | 1355 | -10% | -2% | 1066 | -8% | -0% | 6% of 1412 | +67276% |
