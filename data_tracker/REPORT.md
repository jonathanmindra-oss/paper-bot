# Coin tracker

Updated 2026-11-30 13:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 947 (each once, at first sight)
- Scam filter: 609 pass, 338 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 75 | 70 | -22% | -19% | 37 | -31% | -24% | 0 | - | - | 26% of 72 | +55% |
| jup_trend | 652 | 619 | -1% | -0% | 398 | -3% | -1% | 0 | - | - | 1% of 619 | +228971% |
| soltracker | 232 | 213 | -4% | -36% | 124 | -12% | -50% | 0 | - | - | 12% of 213 | +94% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 947 | 890 | -3% | -1% | 552 | -7% | -2% | 0 | - | - | 5% of 892 | +165115% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 338 | 322 | +3% | -0% | 204 | -2% | -1% | 0 | - | - | 9% of 322 | +446742% |
| pass | 609 | 568 | -7% | -1% | 348 | -10% | -3% | 0 | - | - | 3% of 570 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 280 | 256 | -11% | -39% | 146 | -18% | -52% | 0 | - | - | 12% of 257 | +88% |
| yes | 667 | 634 | +0% | -0% | 406 | -3% | -1% | 0 | - | - | 2% of 635 | +224460% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 295 | 271 | -8% | -33% | 154 | -16% | -48% | 0 | - | - | 15% of 273 | +87% |
| yes | 652 | 619 | -1% | -0% | 398 | -3% | -1% | 0 | - | - | 1% of 619 | +228971% |
