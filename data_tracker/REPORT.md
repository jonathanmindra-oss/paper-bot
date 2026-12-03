# Coin tracker

Updated 2026-12-03 13:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3702 (each once, at first sight)
- Scam filter: 2604 pass, 1098 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 557 | 539 | -4% | -27% | 494 | -44% | -60% | 344 | -47% | -68% | 32% of 543 | +89% |
| jup_trend | 1745 | 1739 | -8% | -0% | 1692 | -11% | -2% | 1453 | -13% | -2% | 9% of 1739 | +53887% |
| soltracker | 1514 | 1492 | -10% | -50% | 1412 | -16% | -59% | 1052 | -32% | -62% | 12% of 1492 | +136% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3702 | 3657 | -9% | -6% | 3488 | -16% | -24% | 2768 | -23% | -30% | 13% of 3661 | +26204% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1098 | 1085 | -0% | -1% | 1037 | -23% | -7% | 845 | -21% | -10% | 15% of 1085 | +87950% |
| pass | 2604 | 2572 | -12% | -10% | 2451 | -13% | -33% | 1923 | -24% | -40% | 12% of 2576 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1915 | 1882 | -12% | -50% | 1773 | -22% | -61% | 1305 | -36% | -64% | 15% of 1883 | +125% |
| yes | 1787 | 1775 | -6% | -0% | 1715 | -10% | -2% | 1463 | -11% | -2% | 11% of 1778 | +53165% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1957 | 1918 | -9% | -46% | 1796 | -21% | -58% | 1315 | -34% | -62% | 17% of 1922 | +124% |
| yes | 1745 | 1739 | -8% | -0% | 1692 | -11% | -2% | 1453 | -13% | -2% | 9% of 1739 | +53887% |
