# Coin tracker

Updated 2026-11-30 18:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1254 (each once, at first sight)
- Scam filter: 817 pass, 437 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 104 | 94 | -26% | -20% | 72 | -44% | -50% | 0 | - | - | 29% of 96 | +56% |
| jup_trend | 812 | 786 | -1% | -0% | 635 | -4% | -1% | 0 | - | - | 1% of 786 | +143516% |
| soltracker | 356 | 338 | -16% | -46% | 213 | -25% | -58% | 0 | - | - | 11% of 338 | +86% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1254 | 1203 | -7% | -1% | 908 | -12% | -3% | 0 | - | - | 6% of 1205 | +100391% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 437 | 417 | +1% | -0% | 328 | -9% | -1% | 0 | - | - | 9% of 417 | +277868% |
| pass | 817 | 786 | -11% | -2% | 580 | -13% | -4% | 0 | - | - | 5% of 788 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 423 | 399 | -19% | -47% | 259 | -30% | -59% | 0 | - | - | 12% of 400 | +78% |
| yes | 831 | 804 | -1% | -0% | 649 | -4% | -1% | 0 | - | - | 3% of 805 | +140423% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 442 | 417 | -18% | -43% | 273 | -30% | -58% | 0 | - | - | 15% of 419 | +80% |
| yes | 812 | 786 | -1% | -0% | 635 | -4% | -1% | 0 | - | - | 1% of 786 | +143516% |
