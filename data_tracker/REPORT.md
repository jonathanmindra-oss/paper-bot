# Coin tracker

Updated 2026-12-01 22:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2306 (each once, at first sight)
- Scam filter: 1586 pass, 720 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 272 | 266 | -19% | -24% | 224 | -45% | -51% | 127 | -50% | -68% | 28% of 268 | +55% |
| jup_trend | 1279 | 1255 | -7% | -0% | 1174 | -10% | -1% | 911 | -6% | -0% | 5% of 1255 | +77637% |
| soltracker | 820 | 807 | -20% | -46% | 715 | -36% | -59% | 442 | -37% | -61% | 12% of 807 | +70% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2306 | 2265 | -12% | -2% | 2056 | -22% | -8% | 1446 | -18% | -8% | 10% of 2267 | +44360% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 720 | 710 | -4% | -0% | 660 | -16% | -2% | 491 | -13% | -1% | 12% of 710 | +138114% |
| pass | 1586 | 1555 | -16% | -6% | 1396 | -24% | -13% | 955 | -21% | -15% | 9% of 1557 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1023 | 1005 | -22% | -47% | 880 | -39% | -60% | 527 | -41% | -62% | 13% of 1006 | +69% |
| yes | 1283 | 1260 | -5% | -0% | 1176 | -8% | -1% | 919 | -6% | -0% | 7% of 1261 | +77503% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1027 | 1010 | -19% | -43% | 882 | -37% | -58% | 535 | -39% | -61% | 15% of 1012 | +67% |
| yes | 1279 | 1255 | -7% | -0% | 1174 | -10% | -1% | 911 | -6% | -0% | 5% of 1255 | +77637% |
