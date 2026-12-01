# Coin tracker

Updated 2026-12-01 21:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2249 (each once, at first sight)
- Scam filter: 1543 pass, 706 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 263 | 248 | -18% | -23% | 213 | -46% | -55% | 116 | -53% | -68% | 28% of 250 | +56% |
| jup_trend | 1253 | 1236 | -7% | -0% | 1161 | -10% | -1% | 893 | -6% | +0% | 5% of 1236 | +78506% |
| soltracker | 796 | 775 | -20% | -46% | 684 | -36% | -59% | 404 | -36% | -61% | 12% of 775 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2249 | 2200 | -12% | -2% | 2006 | -21% | -7% | 1389 | -17% | -7% | 10% of 2202 | +45465% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 706 | 695 | -4% | -0% | 646 | -16% | -1% | 475 | -13% | -1% | 12% of 695 | +141106% |
| pass | 1543 | 1505 | -16% | -5% | 1360 | -24% | -13% | 914 | -20% | -13% | 9% of 1507 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 993 | 965 | -22% | -47% | 841 | -39% | -60% | 484 | -39% | -63% | 13% of 966 | +70% |
| yes | 1256 | 1235 | -4% | -0% | 1165 | -8% | -1% | 905 | -6% | -0% | 7% of 1236 | +78235% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 996 | 964 | -19% | -43% | 845 | -37% | -58% | 496 | -39% | -62% | 15% of 966 | +68% |
| yes | 1253 | 1236 | -7% | -0% | 1161 | -10% | -1% | 893 | -6% | +0% | 5% of 1236 | +78506% |
