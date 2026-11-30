# Coin tracker

Updated 2026-11-30 18:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1242 (each once, at first sight)
- Scam filter: 810 pass, 432 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 103 | 94 | -26% | -20% | 72 | -44% | -50% | 0 | - | - | 29% of 96 | +56% |
| jup_trend | 810 | 785 | -1% | -0% | 633 | -4% | -1% | 0 | - | - | 1% of 785 | +143970% |
| soltracker | 347 | 326 | -15% | -46% | 213 | -25% | -58% | 0 | - | - | 11% of 326 | +86% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1242 | 1190 | -7% | -1% | 906 | -12% | -3% | 0 | - | - | 6% of 1192 | +100612% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 432 | 412 | +1% | -0% | 327 | -9% | -1% | 0 | - | - | 9% of 412 | +278717% |
| pass | 810 | 778 | -11% | -2% | 579 | -13% | -4% | 0 | - | - | 4% of 780 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 414 | 387 | -19% | -47% | 259 | -30% | -59% | 0 | - | - | 12% of 388 | +78% |
| yes | 828 | 803 | -1% | -0% | 647 | -4% | -1% | 0 | - | - | 3% of 804 | +140857% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 432 | 405 | -17% | -43% | 273 | -30% | -58% | 0 | - | - | 15% of 407 | +80% |
| yes | 810 | 785 | -1% | -0% | 633 | -4% | -1% | 0 | - | - | 1% of 785 | +143970% |
