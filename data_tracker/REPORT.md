# Coin tracker

Updated 2026-12-01 22:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2307 (each once, at first sight)
- Scam filter: 1587 pass, 720 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 272 | 266 | -19% | -24% | 224 | -45% | -51% | 128 | -49% | -68% | 28% of 268 | +55% |
| jup_trend | 1280 | 1257 | -7% | -0% | 1176 | -10% | -1% | 914 | -7% | -0% | 6% of 1257 | +77505% |
| soltracker | 820 | 807 | -20% | -46% | 715 | -36% | -59% | 442 | -37% | -61% | 12% of 807 | +70% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2307 | 2267 | -12% | -2% | 2058 | -22% | -8% | 1449 | -19% | -8% | 10% of 2269 | +44317% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 720 | 710 | -4% | -0% | 660 | -16% | -2% | 491 | -13% | -1% | 12% of 710 | +138114% |
| pass | 1587 | 1557 | -16% | -6% | 1398 | -24% | -13% | 958 | -21% | -15% | 9% of 1559 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1023 | 1005 | -22% | -47% | 880 | -39% | -60% | 529 | -41% | -62% | 13% of 1006 | +69% |
| yes | 1284 | 1262 | -5% | -0% | 1178 | -9% | -1% | 920 | -6% | -0% | 7% of 1263 | +77372% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1027 | 1010 | -19% | -43% | 882 | -37% | -58% | 535 | -39% | -61% | 15% of 1012 | +67% |
| yes | 1280 | 1257 | -7% | -0% | 1176 | -10% | -1% | 914 | -7% | -0% | 6% of 1257 | +77505% |
