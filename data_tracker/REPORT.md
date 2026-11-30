# Coin tracker

Updated 2026-11-30 19:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1269 (each once, at first sight)
- Scam filter: 828 pass, 441 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 106 | 97 | -26% | -20% | 73 | -43% | -49% | 0 | - | - | 29% of 99 | +55% |
| jup_trend | 826 | 794 | -1% | -0% | 644 | -4% | -1% | 0 | - | - | 1% of 794 | +141511% |
| soltracker | 356 | 338 | -16% | -46% | 223 | -26% | -58% | 0 | - | - | 11% of 338 | +84% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1269 | 1213 | -7% | -1% | 928 | -12% | -3% | 0 | - | - | 6% of 1215 | +98227% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 441 | 419 | +1% | -0% | 334 | -9% | -1% | 0 | - | - | 9% of 419 | +272876% |
| pass | 828 | 794 | -11% | -2% | 594 | -14% | -4% | 0 | - | - | 5% of 796 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 424 | 402 | -20% | -47% | 270 | -31% | -59% | 0 | - | - | 12% of 403 | +76% |
| yes | 845 | 811 | -1% | -0% | 658 | -5% | -1% | 0 | - | - | 3% of 812 | +138502% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 443 | 419 | -18% | -43% | 284 | -30% | -57% | 0 | - | - | 15% of 421 | +78% |
| yes | 826 | 794 | -1% | -0% | 644 | -4% | -1% | 0 | - | - | 1% of 794 | +141511% |
