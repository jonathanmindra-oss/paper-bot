# Coin tracker

Updated 2026-12-03 14:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3735 (each once, at first sight)
- Scam filter: 2626 pass, 1109 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 574 | 550 | -4% | -27% | 499 | -43% | -57% | 348 | -47% | -68% | 32% of 554 | +90% |
| jup_trend | 1747 | 1744 | -8% | -0% | 1704 | -11% | -2% | 1457 | -13% | -2% | 9% of 1744 | +53508% |
| soltracker | 1528 | 1508 | -11% | -50% | 1430 | -16% | -59% | 1067 | -32% | -62% | 12% of 1508 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3735 | 3688 | -9% | -6% | 3523 | -16% | -24% | 2789 | -23% | -30% | 13% of 3692 | +25944% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1109 | 1094 | -1% | -1% | 1049 | -23% | -7% | 851 | -21% | -10% | 15% of 1094 | +86944% |
| pass | 2626 | 2594 | -12% | -10% | 2474 | -13% | -33% | 1938 | -24% | -40% | 12% of 2598 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1938 | 1906 | -12% | -50% | 1793 | -22% | -61% | 1323 | -36% | -64% | 15% of 1907 | +124% |
| yes | 1797 | 1782 | -5% | -0% | 1730 | -10% | -2% | 1466 | -11% | -2% | 11% of 1785 | +52705% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1988 | 1944 | -10% | -46% | 1819 | -21% | -58% | 1332 | -34% | -62% | 17% of 1948 | +123% |
| yes | 1747 | 1744 | -8% | -0% | 1704 | -11% | -2% | 1457 | -13% | -2% | 9% of 1744 | +53508% |
