# Coin tracker

Updated 2026-12-01 22:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2302 (each once, at first sight)
- Scam filter: 1582 pass, 720 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 271 | 263 | -19% | -24% | 224 | -45% | -51% | 127 | -50% | -68% | 28% of 265 | +55% |
| jup_trend | 1275 | 1254 | -7% | -0% | 1173 | -10% | -1% | 910 | -6% | -0% | 6% of 1254 | +77703% |
| soltracker | 820 | 807 | -20% | -46% | 715 | -36% | -59% | 442 | -37% | -61% | 12% of 807 | +70% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2302 | 2261 | -12% | -2% | 2055 | -22% | -7% | 1445 | -18% | -8% | 10% of 2263 | +44382% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 720 | 709 | -4% | -0% | 660 | -16% | -2% | 490 | -13% | -1% | 12% of 709 | +138114% |
| pass | 1582 | 1552 | -16% | -6% | 1395 | -24% | -13% | 955 | -21% | -15% | 9% of 1554 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1022 | 1004 | -21% | -47% | 879 | -39% | -60% | 527 | -41% | -62% | 13% of 1005 | +69% |
| yes | 1280 | 1257 | -5% | -0% | 1176 | -8% | -1% | 918 | -6% | -0% | 7% of 1258 | +77503% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1027 | 1007 | -19% | -43% | 882 | -37% | -58% | 535 | -39% | -61% | 15% of 1009 | +67% |
| yes | 1275 | 1254 | -7% | -0% | 1173 | -10% | -1% | 910 | -6% | -0% | 6% of 1254 | +77703% |
