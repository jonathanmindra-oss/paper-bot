# Coin tracker

Updated 2026-11-30 22:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1451 (each once, at first sight)
- Scam filter: 960 pass, 491 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 130 | 120 | -26% | -24% | 92 | -46% | -53% | 0 | - | - | 28% of 122 | +47% |
| jup_trend | 914 | 900 | -3% | -0% | 773 | -3% | -1% | 0 | - | - | 2% of 900 | +117900% |
| soltracker | 442 | 420 | -18% | -44% | 305 | -32% | -59% | 0 | - | - | 11% of 420 | +78% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1451 | 1411 | -9% | -1% | 1156 | -14% | -3% | 0 | - | - | 7% of 1413 | +78862% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 491 | 483 | -1% | -0% | 404 | -10% | -1% | 0 | - | - | 9% of 483 | +225604% |
| pass | 960 | 928 | -13% | -2% | 752 | -16% | -5% | 0 | - | - | 6% of 930 | +27% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 530 | 502 | -22% | -46% | 364 | -34% | -60% | 0 | - | - | 12% of 503 | +75% |
| yes | 921 | 909 | -2% | -0% | 792 | -5% | -1% | 0 | - | - | 4% of 910 | +115072% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 537 | 511 | -20% | -42% | 383 | -35% | -59% | 0 | - | - | 15% of 513 | +72% |
| yes | 914 | 900 | -3% | -0% | 773 | -3% | -1% | 0 | - | - | 2% of 900 | +117900% |
