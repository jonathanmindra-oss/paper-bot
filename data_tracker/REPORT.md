# Coin tracker

Updated 2026-11-30 17:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1208 (each once, at first sight)
- Scam filter: 791 pass, 417 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 97 | 92 | -26% | -21% | 62 | -41% | -35% | 0 | - | - | 29% of 94 | +46% |
| jup_trend | 788 | 772 | -1% | -0% | 586 | -4% | -1% | 0 | - | - | 1% of 772 | +155516% |
| soltracker | 338 | 305 | -13% | -45% | 207 | -25% | -58% | 0 | - | - | 11% of 305 | +89% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1208 | 1155 | -6% | -1% | 845 | -11% | -2% | 0 | - | - | 6% of 1157 | +107873% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 417 | 403 | +2% | -0% | 305 | -9% | -1% | 0 | - | - | 9% of 403 | +298820% |
| pass | 791 | 752 | -10% | -1% | 540 | -13% | -3% | 0 | - | - | 4% of 754 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 402 | 364 | -17% | -46% | 246 | -28% | -58% | 0 | - | - | 12% of 365 | +81% |
| yes | 806 | 791 | -0% | -0% | 599 | -4% | -1% | 0 | - | - | 3% of 792 | +152142% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 420 | 383 | -16% | -42% | 259 | -28% | -56% | 0 | - | - | 16% of 385 | +80% |
| yes | 788 | 772 | -1% | -0% | 586 | -4% | -1% | 0 | - | - | 1% of 772 | +155516% |
