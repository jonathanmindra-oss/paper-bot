# Coin tracker

Updated 2026-11-30 18:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1226 (each once, at first sight)
- Scam filter: 802 pass, 424 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 100 | 93 | -26% | -20% | 70 | -43% | -50% | 0 | - | - | 29% of 95 | +56% |
| jup_trend | 797 | 781 | -1% | -0% | 614 | -4% | -1% | 0 | - | - | 1% of 781 | +148424% |
| soltracker | 347 | 326 | -15% | -46% | 213 | -25% | -58% | 0 | - | - | 11% of 326 | +86% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1226 | 1185 | -6% | -1% | 885 | -12% | -2% | 0 | - | - | 6% of 1187 | +102999% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 424 | 411 | +1% | -0% | 322 | -9% | -1% | 0 | - | - | 9% of 411 | +283045% |
| pass | 802 | 774 | -11% | -2% | 563 | -13% | -4% | 0 | - | - | 4% of 776 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 412 | 385 | -19% | -47% | 255 | -30% | -59% | 0 | - | - | 12% of 386 | +79% |
| yes | 814 | 800 | -1% | -0% | 630 | -4% | -1% | 0 | - | - | 3% of 801 | +144658% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 429 | 404 | -17% | -43% | 271 | -30% | -58% | 0 | - | - | 15% of 406 | +80% |
| yes | 797 | 781 | -1% | -0% | 614 | -4% | -1% | 0 | - | - | 1% of 781 | +148424% |
