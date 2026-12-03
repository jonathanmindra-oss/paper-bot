# Coin tracker

Updated 2026-12-03 12:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3664 (each once, at first sight)
- Scam filter: 2579 pass, 1085 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 545 | 532 | -4% | -27% | 488 | -43% | -59% | 338 | -47% | -68% | 32% of 536 | +89% |
| jup_trend | 1740 | 1729 | -8% | -0% | 1683 | -11% | -2% | 1446 | -13% | -2% | 9% of 1729 | +54175% |
| soltracker | 1492 | 1473 | -10% | -50% | 1406 | -16% | -59% | 1036 | -31% | -62% | 12% of 1473 | +137% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3664 | 3623 | -9% | -6% | 3468 | -16% | -24% | 2740 | -22% | -29% | 13% of 3627 | +26355% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1085 | 1078 | +0% | -1% | 1026 | -23% | -6% | 836 | -20% | -9% | 15% of 1078 | +88892% |
| pass | 2579 | 2545 | -12% | -10% | 2442 | -13% | -33% | 1904 | -23% | -39% | 12% of 2549 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1884 | 1858 | -11% | -50% | 1765 | -22% | -61% | 1283 | -35% | -64% | 15% of 1859 | +125% |
| yes | 1780 | 1765 | -6% | -0% | 1703 | -10% | -2% | 1457 | -11% | -2% | 11% of 1768 | +53539% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1924 | 1894 | -9% | -46% | 1785 | -20% | -58% | 1294 | -33% | -62% | 17% of 1898 | +124% |
| yes | 1740 | 1729 | -8% | -0% | 1683 | -11% | -2% | 1446 | -13% | -2% | 9% of 1729 | +54175% |
