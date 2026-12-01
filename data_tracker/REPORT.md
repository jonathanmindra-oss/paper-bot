# Coin tracker

Updated 2026-12-01 19:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2199 (each once, at first sight)
- Scam filter: 1505 pass, 694 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 248 | 237 | -21% | -24% | 203 | -47% | -57% | 108 | -52% | -68% | 28% of 239 | +55% |
| jup_trend | 1235 | 1218 | -6% | -0% | 1132 | -9% | -1% | 859 | -5% | +0% | 5% of 1218 | +80517% |
| soltracker | 775 | 754 | -20% | -45% | 664 | -36% | -59% | 382 | -36% | -61% | 12% of 754 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2199 | 2150 | -12% | -2% | 1952 | -21% | -7% | 1327 | -17% | -6% | 9% of 2152 | +46722% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 694 | 684 | -5% | -0% | 637 | -15% | -1% | 458 | -12% | -1% | 12% of 684 | +143100% |
| pass | 1505 | 1466 | -16% | -5% | 1315 | -24% | -13% | 869 | -19% | -12% | 8% of 1468 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 964 | 932 | -23% | -47% | 816 | -39% | -61% | 452 | -38% | -62% | 13% of 933 | +70% |
| yes | 1235 | 1218 | -4% | -0% | 1136 | -8% | -1% | 875 | -5% | +0% | 6% of 1219 | +80232% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 964 | 932 | -20% | -42% | 820 | -38% | -59% | 468 | -38% | -61% | 15% of 934 | +68% |
| yes | 1235 | 1218 | -6% | -0% | 1132 | -9% | -1% | 859 | -5% | +0% | 5% of 1218 | +80517% |
