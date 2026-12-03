# Coin tracker

Updated 2026-12-03 13:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3717 (each once, at first sight)
- Scam filter: 2615 pass, 1102 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 571 | 544 | -4% | -27% | 499 | -43% | -57% | 347 | -47% | -68% | 32% of 548 | +90% |
| jup_trend | 1746 | 1742 | -8% | -0% | 1701 | -11% | -2% | 1454 | -13% | -2% | 9% of 1742 | +53603% |
| soltracker | 1514 | 1492 | -10% | -50% | 1423 | -16% | -59% | 1063 | -32% | -62% | 12% of 1492 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3717 | 3665 | -9% | -6% | 3513 | -16% | -24% | 2782 | -23% | -30% | 13% of 3669 | +26018% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1102 | 1085 | -0% | -1% | 1045 | -23% | -7% | 850 | -21% | -10% | 15% of 1085 | +87277% |
| pass | 2615 | 2580 | -12% | -10% | 2468 | -13% | -33% | 1932 | -24% | -40% | 12% of 2584 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1923 | 1887 | -12% | -50% | 1786 | -22% | -61% | 1318 | -36% | -64% | 15% of 1888 | +125% |
| yes | 1794 | 1778 | -6% | -0% | 1727 | -10% | -2% | 1464 | -11% | -2% | 11% of 1781 | +52796% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1971 | 1923 | -9% | -46% | 1812 | -20% | -58% | 1328 | -34% | -62% | 17% of 1927 | +123% |
| yes | 1746 | 1742 | -8% | -0% | 1701 | -11% | -2% | 1454 | -13% | -2% | 9% of 1742 | +53603% |
