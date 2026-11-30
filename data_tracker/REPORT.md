# Coin tracker

Updated 2026-11-30 15:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1076 (each once, at first sight)
- Scam filter: 691 pass, 385 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 85 | 80 | -23% | -19% | 44 | -35% | -27% | 0 | - | - | 28% of 82 | +52% |
| jup_trend | 730 | 687 | -1% | -0% | 507 | -3% | -1% | 0 | - | - | 1% of 687 | +179747% |
| soltracker | 273 | 248 | -7% | -40% | 153 | -19% | -54% | 0 | - | - | 11% of 248 | +88% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1076 | 1003 | -4% | -1% | 696 | -8% | -2% | 0 | - | - | 6% of 1005 | +130959% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 385 | 359 | +3% | -0% | 249 | -4% | -1% | 0 | - | - | 9% of 359 | +366012% |
| pass | 691 | 644 | -8% | -1% | 447 | -11% | -3% | 0 | - | - | 4% of 646 | +23% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 327 | 299 | -13% | -40% | 179 | -24% | -55% | 0 | - | - | 12% of 300 | +83% |
| yes | 749 | 704 | -1% | -0% | 517 | -3% | -1% | 0 | - | - | 3% of 705 | +176272% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 346 | 316 | -11% | -36% | 189 | -23% | -50% | 0 | - | - | 15% of 318 | +81% |
| yes | 730 | 687 | -1% | -0% | 507 | -3% | -1% | 0 | - | - | 1% of 687 | +179747% |
