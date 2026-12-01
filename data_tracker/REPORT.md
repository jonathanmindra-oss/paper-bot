# Coin tracker

Updated 2026-12-01 13:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1954 (each once, at first sight)
- Scam filter: 1317 pass, 637 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 205 | 196 | -25% | -32% | 163 | -47% | -60% | 79 | -51% | -67% | 29% of 198 | +55% |
| jup_trend | 1132 | 1104 | -4% | -0% | 1065 | -8% | -1% | 674 | -5% | +0% | 4% of 1104 | +85581% |
| soltracker | 664 | 648 | -21% | -46% | 588 | -34% | -59% | 248 | -33% | -62% | 12% of 648 | +75% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1954 | 1907 | -12% | -2% | 1779 | -19% | -6% | 989 | -15% | -5% | 9% of 1909 | +51262% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 637 | 629 | -5% | -0% | 590 | -14% | -1% | 354 | -11% | -1% | 12% of 629 | +154497% |
| pass | 1317 | 1278 | -15% | -4% | 1189 | -22% | -11% | 635 | -17% | -9% | 8% of 1280 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 817 | 799 | -24% | -49% | 717 | -37% | -60% | 299 | -36% | -63% | 14% of 800 | +73% |
| yes | 1137 | 1108 | -3% | -0% | 1062 | -7% | -1% | 690 | -6% | +0% | 6% of 1109 | +85822% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 822 | 803 | -22% | -44% | 714 | -36% | -59% | 315 | -37% | -63% | 16% of 805 | +71% |
| yes | 1132 | 1104 | -4% | -0% | 1065 | -8% | -1% | 674 | -5% | +0% | 4% of 1104 | +85581% |
