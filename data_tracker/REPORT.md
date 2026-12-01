# Coin tracker

Updated 2026-12-01 20:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2223 (each once, at first sight)
- Scam filter: 1522 pass, 701 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 256 | 246 | -21% | -23% | 208 | -47% | -56% | 113 | -52% | -68% | 27% of 248 | +53% |
| jup_trend | 1244 | 1228 | -7% | -0% | 1152 | -9% | -1% | 882 | -5% | +0% | 5% of 1228 | +79119% |
| soltracker | 783 | 764 | -20% | -46% | 672 | -36% | -59% | 391 | -36% | -61% | 12% of 764 | +70% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2223 | 2179 | -12% | -2% | 1981 | -21% | -7% | 1363 | -17% | -7% | 9% of 2181 | +46038% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 701 | 691 | -5% | -0% | 640 | -15% | -1% | 472 | -12% | -1% | 12% of 691 | +142429% |
| pass | 1522 | 1488 | -16% | -5% | 1341 | -24% | -13% | 891 | -19% | -12% | 8% of 1490 | +34% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 977 | 951 | -23% | -47% | 827 | -40% | -61% | 467 | -39% | -62% | 13% of 952 | +69% |
| yes | 1246 | 1228 | -4% | -0% | 1154 | -8% | -1% | 896 | -5% | +0% | 7% of 1229 | +78981% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 979 | 951 | -20% | -42% | 829 | -38% | -59% | 481 | -39% | -61% | 15% of 953 | +67% |
| yes | 1244 | 1228 | -7% | -0% | 1152 | -9% | -1% | 882 | -5% | +0% | 5% of 1228 | +79119% |
