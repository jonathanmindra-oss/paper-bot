# Coin tracker

Updated 2026-12-03 13:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3704 (each once, at first sight)
- Scam filter: 2606 pass, 1098 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 559 | 539 | -4% | -27% | 496 | -44% | -59% | 344 | -47% | -68% | 32% of 543 | +89% |
| jup_trend | 1745 | 1739 | -8% | -0% | 1697 | -11% | -2% | 1454 | -13% | -2% | 9% of 1739 | +53729% |
| soltracker | 1514 | 1492 | -10% | -50% | 1423 | -16% | -59% | 1052 | -32% | -62% | 12% of 1492 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3704 | 3657 | -9% | -6% | 3506 | -16% | -24% | 2769 | -23% | -30% | 13% of 3661 | +26070% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1098 | 1085 | -0% | -1% | 1041 | -23% | -7% | 845 | -21% | -10% | 15% of 1085 | +87612% |
| pass | 2606 | 2572 | -12% | -10% | 2465 | -13% | -33% | 1924 | -24% | -40% | 12% of 2576 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1916 | 1882 | -12% | -50% | 1784 | -22% | -61% | 1305 | -36% | -64% | 15% of 1883 | +125% |
| yes | 1788 | 1775 | -6% | -0% | 1722 | -10% | -2% | 1464 | -11% | -2% | 11% of 1778 | +52949% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1959 | 1918 | -9% | -46% | 1809 | -21% | -58% | 1315 | -34% | -62% | 17% of 1922 | +123% |
| yes | 1745 | 1739 | -8% | -0% | 1697 | -11% | -2% | 1454 | -13% | -2% | 9% of 1739 | +53729% |
