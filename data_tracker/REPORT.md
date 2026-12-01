# Coin tracker

Updated 2026-12-01 14:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1961 (each once, at first sight)
- Scam filter: 1324 pass, 637 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 207 | 201 | -26% | -33% | 167 | -46% | -56% | 80 | -51% | -68% | 28% of 203 | +56% |
| jup_trend | 1138 | 1110 | -4% | -0% | 1066 | -8% | -1% | 687 | -5% | +0% | 4% of 1110 | +85501% |
| soltracker | 664 | 657 | -21% | -47% | 588 | -34% | -59% | 248 | -33% | -62% | 12% of 657 | +75% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1961 | 1922 | -12% | -2% | 1784 | -19% | -6% | 1003 | -15% | -5% | 9% of 1924 | +51118% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 637 | 632 | -5% | -0% | 590 | -14% | -1% | 359 | -11% | -1% | 12% of 632 | +154497% |
| pass | 1324 | 1290 | -15% | -4% | 1194 | -22% | -11% | 644 | -17% | -9% | 8% of 1292 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 818 | 808 | -24% | -49% | 718 | -37% | -60% | 299 | -36% | -63% | 14% of 809 | +74% |
| yes | 1143 | 1114 | -3% | -0% | 1066 | -7% | -1% | 704 | -6% | +0% | 6% of 1115 | +85500% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 823 | 812 | -22% | -44% | 718 | -35% | -58% | 316 | -37% | -63% | 16% of 814 | +71% |
| yes | 1138 | 1110 | -4% | -0% | 1066 | -8% | -1% | 687 | -5% | +0% | 4% of 1110 | +85501% |
