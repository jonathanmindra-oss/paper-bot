# Coin tracker

Updated 2026-12-09 23:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7966 (each once, at first sight)
- Scam filter: 5841 pass, 2125 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2773 | 2768 | -13% | -1% | 2731 | -20% | -5% | 2649 | -23% | -10% | 14% of 2768 | +33409% |
| soltracker | 4136 | 4105 | -16% | -48% | 4033 | -29% | -60% | 3691 | -40% | -63% | 15% of 4108 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7966 | 7926 | -14% | -19% | 7819 | -26% | -48% | 7399 | -33% | -54% | 18% of 7933 | +11730% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2125 | 2116 | -6% | -4% | 2089 | -32% | -38% | 1971 | -33% | -51% | 22% of 2117 | +43684% |
| pass | 5841 | 5810 | -17% | -26% | 5730 | -23% | -49% | 5428 | -33% | -55% | 16% of 5816 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5135 | 5100 | -17% | -47% | 5019 | -30% | -59% | 4654 | -40% | -64% | 17% of 5104 | +100% |
| yes | 2831 | 2826 | -8% | -0% | 2800 | -17% | -3% | 2745 | -21% | -8% | 19% of 2829 | +32585% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5167 | 5132 | -15% | -40% | 5062 | -28% | -56% | 4736 | -39% | -61% | 20% of 5139 | +98% |
| yes | 2773 | 2768 | -13% | -1% | 2731 | -20% | -5% | 2649 | -23% | -10% | 14% of 2768 | +33409% |
