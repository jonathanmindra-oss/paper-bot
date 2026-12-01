# Coin tracker

Updated 2026-12-01 20:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2201 (each once, at first sight)
- Scam filter: 1506 pass, 695 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 250 | 239 | -21% | -23% | 205 | -47% | -57% | 113 | -52% | -68% | 28% of 241 | +54% |
| jup_trend | 1235 | 1222 | -7% | -0% | 1138 | -9% | -1% | 870 | -5% | +0% | 5% of 1222 | +80092% |
| soltracker | 775 | 754 | -20% | -45% | 664 | -36% | -59% | 382 | -36% | -61% | 12% of 754 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2201 | 2156 | -12% | -2% | 1959 | -21% | -7% | 1343 | -17% | -6% | 9% of 2158 | +46555% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 695 | 686 | -5% | -0% | 637 | -15% | -1% | 463 | -12% | -1% | 12% of 686 | +143100% |
| pass | 1506 | 1470 | -16% | -5% | 1322 | -24% | -12% | 880 | -19% | -12% | 8% of 1472 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 966 | 936 | -23% | -47% | 817 | -39% | -61% | 456 | -39% | -62% | 13% of 937 | +70% |
| yes | 1235 | 1220 | -4% | -0% | 1142 | -8% | -1% | 887 | -5% | +0% | 6% of 1221 | +79811% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 966 | 934 | -20% | -42% | 821 | -38% | -59% | 473 | -38% | -61% | 15% of 936 | +68% |
| yes | 1235 | 1222 | -7% | -0% | 1138 | -9% | -1% | 870 | -5% | +0% | 5% of 1222 | +80092% |
