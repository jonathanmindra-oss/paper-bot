# Coin tracker

Updated 2026-12-01 13:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1928 (each once, at first sight)
- Scam filter: 1295 pass, 633 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 204 | 194 | -26% | -34% | 159 | -46% | -60% | 73 | -51% | -68% | 29% of 196 | +56% |
| jup_trend | 1114 | 1096 | -4% | -0% | 1058 | -9% | -1% | 649 | -5% | +0% | 4% of 1096 | +86148% |
| soltracker | 657 | 644 | -21% | -46% | 582 | -34% | -59% | 232 | -32% | -62% | 12% of 644 | +74% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1928 | 1893 | -12% | -2% | 1762 | -19% | -6% | 942 | -14% | -5% | 9% of 1895 | +51756% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 633 | 627 | -5% | -0% | 580 | -14% | -1% | 337 | -11% | -1% | 12% of 627 | +157160% |
| pass | 1295 | 1266 | -15% | -4% | 1182 | -22% | -11% | 605 | -17% | -9% | 8% of 1268 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 810 | 792 | -24% | -49% | 707 | -37% | -60% | 279 | -35% | -63% | 14% of 793 | +74% |
| yes | 1118 | 1101 | -2% | -0% | 1055 | -7% | -1% | 663 | -6% | +0% | 6% of 1102 | +86391% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 814 | 797 | -22% | -44% | 704 | -35% | -59% | 293 | -36% | -63% | 16% of 799 | +71% |
| yes | 1114 | 1096 | -4% | -0% | 1058 | -9% | -1% | 649 | -5% | +0% | 4% of 1096 | +86148% |
