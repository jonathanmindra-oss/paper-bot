# Coin tracker

Updated 2026-12-01 20:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2213 (each once, at first sight)
- Scam filter: 1517 pass, 696 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 250 | 240 | -21% | -23% | 206 | -47% | -56% | 113 | -52% | -68% | 28% of 242 | +54% |
| jup_trend | 1239 | 1224 | -7% | -0% | 1141 | -9% | -1% | 875 | -5% | +0% | 5% of 1224 | +79882% |
| soltracker | 783 | 764 | -20% | -46% | 672 | -36% | -59% | 391 | -36% | -61% | 12% of 764 | +70% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2213 | 2169 | -12% | -2% | 1970 | -21% | -7% | 1356 | -17% | -7% | 9% of 2171 | +46295% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 696 | 690 | -5% | -0% | 638 | -15% | -1% | 469 | -13% | -1% | 12% of 690 | +142875% |
| pass | 1517 | 1479 | -16% | -5% | 1332 | -24% | -13% | 887 | -19% | -12% | 8% of 1481 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 974 | 948 | -23% | -47% | 825 | -39% | -61% | 466 | -39% | -62% | 13% of 949 | +69% |
| yes | 1239 | 1221 | -4% | -0% | 1145 | -8% | -1% | 890 | -6% | +0% | 7% of 1222 | +79601% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 974 | 945 | -20% | -42% | 829 | -38% | -59% | 481 | -39% | -61% | 15% of 947 | +67% |
| yes | 1239 | 1224 | -7% | -0% | 1141 | -9% | -1% | 875 | -5% | +0% | 5% of 1224 | +79882% |
