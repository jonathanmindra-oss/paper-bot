# Coin tracker

Updated 2026-12-03 13:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3715 (each once, at first sight)
- Scam filter: 2614 pass, 1101 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 569 | 543 | -4% | -26% | 497 | -44% | -58% | 347 | -47% | -68% | 32% of 547 | +89% |
| jup_trend | 1746 | 1741 | -8% | -0% | 1701 | -11% | -2% | 1454 | -13% | -2% | 9% of 1741 | +53603% |
| soltracker | 1514 | 1492 | -10% | -50% | 1423 | -16% | -59% | 1063 | -32% | -62% | 12% of 1492 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3715 | 3663 | -9% | -6% | 3511 | -16% | -24% | 2782 | -23% | -30% | 13% of 3667 | +26033% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1101 | 1085 | -0% | -1% | 1044 | -23% | -7% | 850 | -21% | -10% | 15% of 1085 | +87360% |
| pass | 2614 | 2578 | -12% | -10% | 2467 | -13% | -33% | 1932 | -24% | -40% | 12% of 2582 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1921 | 1886 | -12% | -50% | 1785 | -22% | -61% | 1318 | -36% | -64% | 15% of 1887 | +124% |
| yes | 1794 | 1777 | -6% | -0% | 1726 | -10% | -2% | 1464 | -11% | -2% | 11% of 1780 | +52827% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1969 | 1922 | -9% | -46% | 1810 | -21% | -58% | 1328 | -34% | -62% | 17% of 1926 | +123% |
| yes | 1746 | 1741 | -8% | -0% | 1701 | -11% | -2% | 1454 | -13% | -2% | 9% of 1741 | +53603% |
