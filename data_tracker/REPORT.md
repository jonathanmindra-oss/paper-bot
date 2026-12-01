# Coin tracker

Updated 2026-12-01 14:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2001 (each once, at first sight)
- Scam filter: 1357 pass, 644 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 212 | 203 | -25% | -30% | 169 | -46% | -57% | 81 | -51% | -67% | 28% of 205 | +56% |
| jup_trend | 1157 | 1132 | -5% | -0% | 1072 | -8% | -1% | 728 | -3% | +0% | 4% of 1132 | +85023% |
| soltracker | 684 | 664 | -21% | -46% | 601 | -34% | -59% | 273 | -34% | -61% | 12% of 664 | +74% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2001 | 1952 | -12% | -2% | 1805 | -20% | -6% | 1070 | -14% | -5% | 9% of 1954 | +50524% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 644 | 637 | -5% | -0% | 595 | -14% | -1% | 384 | -11% | -1% | 12% of 637 | +153200% |
| pass | 1357 | 1315 | -15% | -4% | 1210 | -22% | -11% | 686 | -15% | -8% | 8% of 1317 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 841 | 816 | -24% | -49% | 732 | -38% | -61% | 324 | -37% | -62% | 14% of 817 | +73% |
| yes | 1160 | 1136 | -3% | -0% | 1073 | -7% | -1% | 746 | -4% | +0% | 6% of 1137 | +84942% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 844 | 820 | -22% | -44% | 733 | -36% | -59% | 342 | -37% | -62% | 16% of 822 | +71% |
| yes | 1157 | 1132 | -5% | -0% | 1072 | -8% | -1% | 728 | -3% | +0% | 4% of 1132 | +85023% |
