# Coin tracker

Updated 2026-12-01 22:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2290 (each once, at first sight)
- Scam filter: 1573 pass, 717 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 271 | 259 | -19% | -24% | 222 | -44% | -51% | 122 | -51% | -69% | 28% of 261 | +55% |
| jup_trend | 1268 | 1251 | -7% | -0% | 1172 | -10% | -1% | 904 | -6% | -0% | 5% of 1251 | +77769% |
| soltracker | 815 | 796 | -19% | -46% | 704 | -36% | -59% | 432 | -37% | -61% | 12% of 796 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2290 | 2243 | -12% | -2% | 2041 | -21% | -7% | 1426 | -18% | -8% | 10% of 2245 | +44686% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 717 | 706 | -4% | -0% | 655 | -15% | -2% | 486 | -13% | -1% | 12% of 706 | +139169% |
| pass | 1573 | 1537 | -15% | -5% | 1386 | -24% | -13% | 940 | -21% | -15% | 9% of 1539 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1016 | 990 | -21% | -47% | 866 | -39% | -60% | 515 | -40% | -63% | 13% of 991 | +70% |
| yes | 1274 | 1253 | -5% | -0% | 1175 | -8% | -1% | 911 | -6% | -0% | 7% of 1254 | +77569% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1022 | 992 | -18% | -42% | 869 | -37% | -58% | 522 | -39% | -61% | 15% of 994 | +68% |
| yes | 1268 | 1251 | -7% | -0% | 1172 | -10% | -1% | 904 | -6% | -0% | 5% of 1251 | +77769% |
