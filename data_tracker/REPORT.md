# Coin tracker

Updated 2026-12-01 20:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2242 (each once, at first sight)
- Scam filter: 1538 pass, 704 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 260 | 246 | -21% | -23% | 210 | -47% | -56% | 114 | -52% | -68% | 27% of 248 | +53% |
| jup_trend | 1249 | 1235 | -7% | -0% | 1157 | -9% | -1% | 886 | -5% | +0% | 5% of 1235 | +78777% |
| soltracker | 796 | 775 | -20% | -46% | 684 | -36% | -59% | 404 | -36% | -61% | 12% of 775 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2242 | 2197 | -12% | -2% | 1999 | -21% | -7% | 1381 | -17% | -7% | 10% of 2199 | +45624% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 704 | 694 | -5% | -0% | 644 | -16% | -1% | 474 | -12% | -1% | 12% of 694 | +141544% |
| pass | 1538 | 1503 | -16% | -5% | 1355 | -24% | -13% | 907 | -20% | -12% | 9% of 1505 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 990 | 963 | -23% | -47% | 840 | -39% | -61% | 481 | -39% | -63% | 13% of 964 | +69% |
| yes | 1252 | 1234 | -4% | -0% | 1159 | -8% | -1% | 900 | -5% | -0% | 7% of 1235 | +78640% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 993 | 962 | -20% | -43% | 842 | -37% | -58% | 495 | -38% | -62% | 15% of 964 | +68% |
| yes | 1249 | 1235 | -7% | -0% | 1157 | -9% | -1% | 886 | -5% | +0% | 5% of 1235 | +78777% |
