# Coin tracker

Updated 2026-12-02 04:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2523 (each once, at first sight)
- Scam filter: 1755 pass, 768 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 298 | 292 | -22% | -31% | 266 | -41% | -52% | 143 | -50% | -68% | 30% of 294 | +61% |
| jup_trend | 1382 | 1361 | -7% | -0% | 1264 | -12% | -1% | 996 | -8% | -0% | 6% of 1361 | +72110% |
| soltracker | 915 | 900 | -16% | -46% | 815 | -35% | -59% | 545 | -41% | -62% | 12% of 900 | +70% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2523 | 2481 | -11% | -3% | 2282 | -22% | -10% | 1649 | -22% | -11% | 10% of 2483 | +39973% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 768 | 758 | -2% | -0% | 716 | -16% | -2% | 547 | -16% | -2% | 13% of 758 | +127316% |
| pass | 1755 | 1723 | -15% | -6% | 1566 | -25% | -18% | 1102 | -24% | -22% | 9% of 1725 | +38% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1139 | 1120 | -19% | -49% | 1013 | -37% | -60% | 650 | -44% | -63% | 14% of 1121 | +70% |
| yes | 1384 | 1361 | -5% | -0% | 1269 | -10% | -1% | 999 | -7% | -0% | 7% of 1362 | +71825% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1141 | 1120 | -16% | -44% | 1018 | -35% | -58% | 653 | -42% | -62% | 15% of 1122 | +69% |
| yes | 1382 | 1361 | -7% | -0% | 1264 | -12% | -1% | 996 | -8% | -0% | 6% of 1361 | +72110% |
