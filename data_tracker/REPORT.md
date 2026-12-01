# Coin tracker

Updated 2026-12-01 13:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1927 (each once, at first sight)
- Scam filter: 1294 pass, 633 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 204 | 192 | -25% | -32% | 159 | -46% | -60% | 73 | -51% | -68% | 29% of 194 | +56% |
| jup_trend | 1113 | 1095 | -4% | -0% | 1057 | -9% | -1% | 646 | -5% | +0% | 4% of 1095 | +86229% |
| soltracker | 657 | 644 | -21% | -46% | 582 | -34% | -59% | 223 | -31% | -62% | 12% of 644 | +74% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1927 | 1890 | -11% | -2% | 1761 | -19% | -6% | 930 | -14% | -4% | 9% of 1892 | +51786% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 633 | 625 | -4% | -0% | 579 | -14% | -1% | 334 | -10% | -1% | 12% of 625 | +157431% |
| pass | 1294 | 1265 | -15% | -4% | 1182 | -22% | -11% | 596 | -16% | -9% | 8% of 1267 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 809 | 790 | -24% | -49% | 707 | -37% | -60% | 270 | -35% | -63% | 14% of 791 | +74% |
| yes | 1118 | 1100 | -2% | -0% | 1054 | -7% | -1% | 660 | -6% | +0% | 6% of 1101 | +86473% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 814 | 795 | -21% | -44% | 704 | -35% | -59% | 284 | -35% | -63% | 16% of 797 | +71% |
| yes | 1113 | 1095 | -4% | -0% | 1057 | -9% | -1% | 646 | -5% | +0% | 4% of 1095 | +86229% |
