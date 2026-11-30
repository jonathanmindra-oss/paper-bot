# Coin tracker

Updated 2026-11-30 21:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1409 (each once, at first sight)
- Scam filter: 927 pass, 482 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 121 | 113 | -29% | -24% | 87 | -45% | -50% | 0 | - | - | 29% of 115 | +50% |
| jup_trend | 897 | 881 | -2% | -0% | 740 | -3% | -1% | 0 | - | - | 2% of 881 | +123157% |
| soltracker | 420 | 391 | -18% | -45% | 279 | -30% | -58% | 0 | - | - | 10% of 391 | +80% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1409 | 1362 | -9% | -1% | 1093 | -13% | -3% | 0 | - | - | 7% of 1364 | +83406% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 482 | 472 | -1% | -0% | 389 | -10% | -1% | 0 | - | - | 9% of 472 | +234302% |
| pass | 927 | 890 | -13% | -2% | 704 | -14% | -4% | 0 | - | - | 5% of 892 | +27% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 502 | 467 | -22% | -47% | 334 | -32% | -58% | 0 | - | - | 12% of 468 | +77% |
| yes | 907 | 895 | -2% | -0% | 759 | -4% | -1% | 0 | - | - | 4% of 896 | +120075% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 512 | 481 | -20% | -43% | 353 | -34% | -57% | 0 | - | - | 15% of 483 | +74% |
| yes | 897 | 881 | -2% | -0% | 740 | -3% | -1% | 0 | - | - | 2% of 881 | +123157% |
