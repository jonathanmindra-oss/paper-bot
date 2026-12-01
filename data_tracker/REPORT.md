# Coin tracker

Updated 2026-12-01 01:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1563 (each once, at first sight)
- Scam filter: 1041 pass, 522 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 137 | 130 | -27% | -25% | 104 | -47% | -53% | 0 | - | - | 28% of 132 | +45% |
| jup_trend | 966 | 936 | -4% | -0% | 835 | -5% | -1% | 0 | - | - | 4% of 936 | +109147% |
| soltracker | 495 | 477 | -20% | -44% | 367 | -35% | -59% | 0 | - | - | 11% of 477 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1563 | 1508 | -10% | -1% | 1286 | -16% | -3% | 0 | - | - | 8% of 1510 | +70892% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 522 | 505 | -2% | -0% | 445 | -12% | -1% | 0 | - | - | 10% of 505 | +204820% |
| pass | 1041 | 1003 | -15% | -2% | 841 | -18% | -6% | 0 | - | - | 7% of 1005 | +27% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 591 | 567 | -24% | -46% | 434 | -37% | -60% | 0 | - | - | 13% of 568 | +68% |
| yes | 972 | 941 | -2% | -0% | 852 | -6% | -1% | 0 | - | - | 5% of 942 | +106969% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 597 | 572 | -21% | -42% | 451 | -37% | -59% | 0 | - | - | 15% of 574 | +66% |
| yes | 966 | 936 | -4% | -0% | 835 | -5% | -1% | 0 | - | - | 4% of 936 | +109147% |
