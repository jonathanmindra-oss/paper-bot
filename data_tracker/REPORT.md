# Coin tracker

Updated 2026-12-01 19:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2195 (each once, at first sight)
- Scam filter: 1502 pass, 693 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 248 | 236 | -21% | -24% | 203 | -47% | -57% | 107 | -52% | -68% | 29% of 238 | +55% |
| jup_trend | 1231 | 1217 | -6% | -0% | 1129 | -9% | -1% | 857 | -5% | +0% | 5% of 1217 | +80731% |
| soltracker | 775 | 754 | -20% | -45% | 664 | -36% | -59% | 382 | -36% | -61% | 12% of 754 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2195 | 2148 | -12% | -2% | 1949 | -21% | -7% | 1324 | -16% | -6% | 9% of 2150 | +46793% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 693 | 684 | -5% | -0% | 635 | -15% | -1% | 457 | -12% | -1% | 12% of 684 | +143551% |
| pass | 1502 | 1464 | -16% | -5% | 1314 | -24% | -13% | 867 | -19% | -12% | 8% of 1466 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 964 | 930 | -23% | -47% | 816 | -39% | -61% | 451 | -38% | -62% | 13% of 931 | +70% |
| yes | 1231 | 1218 | -4% | -0% | 1133 | -8% | -1% | 873 | -5% | +0% | 6% of 1219 | +80444% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 964 | 931 | -20% | -42% | 820 | -38% | -59% | 467 | -38% | -61% | 15% of 933 | +68% |
| yes | 1231 | 1217 | -6% | -0% | 1129 | -9% | -1% | 857 | -5% | +0% | 5% of 1217 | +80731% |
