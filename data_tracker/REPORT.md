# Coin tracker

Updated 2026-12-03 14:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3736 (each once, at first sight)
- Scam filter: 2626 pass, 1110 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 575 | 552 | -5% | -27% | 499 | -43% | -57% | 349 | -47% | -68% | 32% of 556 | +90% |
| jup_trend | 1747 | 1745 | -8% | -0% | 1706 | -11% | -2% | 1458 | -13% | -2% | 9% of 1745 | +53446% |
| soltracker | 1528 | 1508 | -11% | -50% | 1430 | -16% | -59% | 1067 | -32% | -62% | 12% of 1508 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3736 | 3691 | -9% | -6% | 3525 | -16% | -24% | 2791 | -23% | -31% | 13% of 3695 | +25930% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1110 | 1095 | -1% | -1% | 1049 | -23% | -7% | 851 | -21% | -10% | 15% of 1095 | +86944% |
| pass | 2626 | 2596 | -12% | -10% | 2476 | -13% | -33% | 1940 | -24% | -40% | 12% of 2600 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1938 | 1908 | -12% | -50% | 1793 | -22% | -61% | 1324 | -36% | -64% | 15% of 1909 | +124% |
| yes | 1798 | 1783 | -5% | -0% | 1732 | -10% | -2% | 1467 | -11% | -2% | 11% of 1786 | +52644% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1989 | 1946 | -10% | -46% | 1819 | -21% | -58% | 1333 | -34% | -62% | 17% of 1950 | +123% |
| yes | 1747 | 1745 | -8% | -0% | 1706 | -11% | -2% | 1458 | -13% | -2% | 9% of 1745 | +53446% |
