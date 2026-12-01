# Coin tracker

Updated 2026-12-01 20:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2226 (each once, at first sight)
- Scam filter: 1525 pass, 701 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 259 | 246 | -21% | -23% | 210 | -47% | -56% | 113 | -52% | -68% | 27% of 248 | +53% |
| jup_trend | 1246 | 1231 | -7% | -0% | 1155 | -9% | -1% | 886 | -5% | +0% | 5% of 1231 | +78914% |
| soltracker | 783 | 775 | -20% | -46% | 684 | -36% | -59% | 404 | -36% | -61% | 12% of 775 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2226 | 2193 | -12% | -2% | 1997 | -21% | -7% | 1380 | -17% | -7% | 9% of 2195 | +45670% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 701 | 693 | -5% | -0% | 643 | -16% | -1% | 474 | -12% | -1% | 12% of 693 | +141765% |
| pass | 1525 | 1500 | -16% | -5% | 1354 | -24% | -13% | 906 | -20% | -12% | 8% of 1502 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 978 | 963 | -23% | -47% | 840 | -39% | -61% | 480 | -39% | -63% | 13% of 964 | +69% |
| yes | 1248 | 1230 | -4% | -0% | 1157 | -8% | -1% | 900 | -5% | -0% | 6% of 1231 | +78776% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 980 | 962 | -20% | -43% | 842 | -37% | -58% | 494 | -38% | -61% | 15% of 964 | +68% |
| yes | 1246 | 1231 | -7% | -0% | 1155 | -9% | -1% | 886 | -5% | +0% | 5% of 1231 | +78914% |
