# Coin tracker

Updated 2026-11-30 18:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1259 (each once, at first sight)
- Scam filter: 821 pass, 438 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 104 | 95 | -26% | -20% | 72 | -44% | -50% | 0 | - | - | 30% of 97 | +56% |
| jup_trend | 817 | 788 | -1% | -0% | 639 | -4% | -1% | 0 | - | - | 1% of 788 | +142618% |
| soltracker | 356 | 338 | -16% | -46% | 223 | -26% | -58% | 0 | - | - | 11% of 338 | +84% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1259 | 1206 | -7% | -1% | 922 | -12% | -3% | 0 | - | - | 6% of 1208 | +98867% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 438 | 417 | +1% | -0% | 333 | -9% | -1% | 0 | - | - | 9% of 417 | +273696% |
| pass | 821 | 789 | -11% | -2% | 589 | -14% | -4% | 0 | - | - | 5% of 791 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 423 | 401 | -20% | -47% | 270 | -31% | -59% | 0 | - | - | 12% of 402 | +76% |
| yes | 836 | 805 | -1% | -0% | 652 | -5% | -1% | 0 | - | - | 3% of 806 | +139777% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 442 | 418 | -18% | -43% | 283 | -30% | -58% | 0 | - | - | 15% of 420 | +78% |
| yes | 817 | 788 | -1% | -0% | 639 | -4% | -1% | 0 | - | - | 1% of 788 | +142618% |
