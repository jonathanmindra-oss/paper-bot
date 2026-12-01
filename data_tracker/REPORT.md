# Coin tracker

Updated 2026-12-01 18:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2131 (each once, at first sight)
- Scam filter: 1451 pass, 680 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 234 | 225 | -23% | -25% | 192 | -47% | -57% | 98 | -52% | -68% | 30% of 227 | +54% |
| jup_trend | 1206 | 1187 | -6% | -0% | 1095 | -9% | -1% | 795 | -4% | +0% | 5% of 1187 | +83237% |
| soltracker | 750 | 729 | -22% | -47% | 644 | -36% | -59% | 347 | -34% | -61% | 12% of 729 | +72% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2131 | 2084 | -13% | -2% | 1890 | -21% | -7% | 1222 | -16% | -6% | 10% of 2086 | +48253% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 680 | 667 | -5% | -0% | 625 | -15% | -1% | 422 | -12% | -1% | 12% of 667 | +145847% |
| pass | 1451 | 1417 | -16% | -4% | 1265 | -23% | -12% | 800 | -18% | -11% | 9% of 1419 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 924 | 895 | -24% | -47% | 790 | -39% | -61% | 411 | -38% | -63% | 14% of 896 | +71% |
| yes | 1207 | 1189 | -4% | -0% | 1100 | -8% | -1% | 811 | -5% | +0% | 6% of 1190 | +82857% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 925 | 897 | -22% | -43% | 795 | -37% | -59% | 427 | -38% | -62% | 16% of 899 | +69% |
| yes | 1206 | 1187 | -6% | -0% | 1095 | -9% | -1% | 795 | -4% | +0% | 5% of 1187 | +83237% |
