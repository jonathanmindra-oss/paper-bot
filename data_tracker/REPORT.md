# Coin tracker

Updated 2026-11-30 10:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 771 (each once, at first sight)
- Scam filter: 498 pass, 273 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 52 | 46 | -19% | -13% | 13 | -21% | -13% | 0 | - | - | 21% of 48 | +51% |
| jup_trend | 555 | 514 | -0% | -0% | 171 | -3% | -1% | 0 | - | - | 0% of 514 | +6% |
| soltracker | 173 | 153 | -3% | -30% | 67 | +7% | -22% | 0 | - | - | 12% of 153 | +89% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 771 | 704 | -2% | -0% | 247 | -0% | -1% | 0 | - | - | 4% of 706 | +30% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 273 | 253 | +5% | -0% | 106 | +13% | -0% | 0 | - | - | 7% of 253 | +47% |
| pass | 498 | 451 | -6% | -1% | 141 | -10% | -2% | 0 | - | - | 2% of 453 | +17% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 204 | 181 | -10% | -35% | 74 | +1% | -24% | 0 | - | - | 13% of 182 | +85% |
| yes | 567 | 523 | +1% | -0% | 173 | -1% | -1% | 0 | - | - | 1% of 524 | +7% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 216 | 190 | -6% | -23% | 76 | +5% | -17% | 0 | - | - | 14% of 192 | +85% |
| yes | 555 | 514 | -0% | -0% | 171 | -3% | -1% | 0 | - | - | 0% of 514 | +6% |
