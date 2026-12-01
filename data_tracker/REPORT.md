# Coin tracker

Updated 2026-12-01 14:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1958 (each once, at first sight)
- Scam filter: 1321 pass, 637 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 206 | 197 | -25% | -30% | 167 | -46% | -56% | 79 | -51% | -67% | 29% of 199 | +56% |
| jup_trend | 1135 | 1107 | -4% | -0% | 1065 | -8% | -1% | 681 | -5% | +0% | 4% of 1107 | +85581% |
| soltracker | 664 | 648 | -21% | -46% | 588 | -34% | -59% | 248 | -33% | -62% | 12% of 648 | +75% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1958 | 1911 | -12% | -2% | 1783 | -19% | -6% | 996 | -15% | -5% | 9% of 1913 | +51147% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 637 | 630 | -4% | -0% | 590 | -14% | -1% | 358 | -11% | -1% | 12% of 630 | +154497% |
| pass | 1321 | 1281 | -15% | -4% | 1193 | -22% | -11% | 638 | -17% | -9% | 8% of 1283 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 818 | 799 | -24% | -49% | 718 | -37% | -60% | 299 | -36% | -63% | 14% of 800 | +74% |
| yes | 1140 | 1112 | -3% | -0% | 1065 | -7% | -1% | 697 | -6% | +0% | 6% of 1113 | +85580% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 823 | 804 | -22% | -44% | 718 | -35% | -58% | 315 | -37% | -63% | 16% of 806 | +71% |
| yes | 1135 | 1107 | -4% | -0% | 1065 | -8% | -1% | 681 | -5% | +0% | 4% of 1107 | +85581% |
