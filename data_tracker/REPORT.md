# Coin tracker

Updated 2026-11-30 12:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 908 (each once, at first sight)
- Scam filter: 581 pass, 327 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 74 | 62 | -27% | -19% | 31 | -31% | -19% | 0 | - | - | 28% of 64 | +58% |
| jup_trend | 633 | 583 | -1% | -0% | 375 | -3% | -1% | 0 | - | - | 1% of 583 | +243013% |
| soltracker | 213 | 198 | -3% | -35% | 106 | -6% | -48% | 0 | - | - | 12% of 198 | +94% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 908 | 833 | -3% | -1% | 507 | -5% | -2% | 0 | - | - | 5% of 835 | +179766% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 327 | 300 | +4% | -0% | 188 | -0% | -1% | 0 | - | - | 9% of 300 | +484756% |
| pass | 581 | 533 | -7% | -1% | 319 | -8% | -2% | 0 | - | - | 3% of 535 | +23% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 260 | 237 | -10% | -37% | 125 | -12% | -49% | 0 | - | - | 13% of 238 | +88% |
| yes | 648 | 596 | -1% | -0% | 382 | -3% | -1% | 0 | - | - | 2% of 597 | +238562% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 275 | 250 | -9% | -33% | 132 | -10% | -45% | 0 | - | - | 15% of 252 | +88% |
| yes | 633 | 583 | -1% | -0% | 375 | -3% | -1% | 0 | - | - | 1% of 583 | +243013% |
