# Coin tracker

Updated 2026-12-26 20:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18149 (each once, at first sight)
- Scam filter: 12501 pass, 5648 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4802 | 4796 | -17% | -7% | 4775 | -30% | -31% | 4689 | -34% | -45% | 22% of 4796 | +19145% |
| soltracker | 12405 | 12372 | -19% | -51% | 12245 | -32% | -60% | 11919 | -35% | -64% | 16% of 12379 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18149 | 18106 | -18% | -43% | 17960 | -31% | -57% | 17558 | -34% | -62% | 18% of 18117 | +5164% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5648 | 5632 | -13% | -39% | 5575 | -39% | -61% | 5442 | -41% | -65% | 23% of 5636 | +16439% |
| pass | 12501 | 12474 | -19% | -44% | 12385 | -27% | -56% | 12116 | -31% | -61% | 16% of 12481 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13920 | 13884 | -20% | -51% | 13752 | -33% | -61% | 13411 | -36% | -65% | 17% of 13892 | +103% |
| yes | 4229 | 4222 | -10% | -2% | 4208 | -23% | -9% | 4147 | -27% | -18% | 23% of 4225 | +21710% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13321 | 13284 | -18% | -49% | 13159 | -31% | -59% | 12843 | -34% | -63% | 17% of 13295 | +102% |
| yes | 4802 | 4796 | -17% | -7% | 4775 | -30% | -31% | 4689 | -34% | -45% | 22% of 4796 | +19145% |
