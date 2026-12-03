# Coin tracker

Updated 2026-12-03 10:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3586 (each once, at first sight)
- Scam filter: 2520 pass, 1066 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 524 | 506 | -4% | -28% | 469 | -45% | -60% | 321 | -46% | -67% | 32% of 510 | +89% |
| jup_trend | 1721 | 1710 | -8% | -0% | 1616 | -11% | -2% | 1429 | -12% | -2% | 9% of 1710 | +56420% |
| soltracker | 1452 | 1440 | -10% | -50% | 1366 | -15% | -59% | 988 | -30% | -62% | 12% of 1440 | +139% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3586 | 3546 | -9% | -6% | 3346 | -16% | -25% | 2662 | -22% | -27% | 13% of 3550 | +27314% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1066 | 1056 | -0% | -1% | 991 | -22% | -6% | 805 | -19% | -7% | 15% of 1056 | +92030% |
| pass | 2520 | 2490 | -12% | -10% | 2355 | -13% | -34% | 1857 | -23% | -37% | 12% of 2494 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1830 | 1807 | -11% | -50% | 1714 | -21% | -61% | 1226 | -35% | -64% | 15% of 1808 | +127% |
| yes | 1756 | 1739 | -6% | -0% | 1632 | -10% | -2% | 1436 | -10% | -2% | 11% of 1742 | +55867% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1865 | 1836 | -9% | -46% | 1730 | -20% | -58% | 1233 | -32% | -62% | 17% of 1840 | +126% |
| yes | 1721 | 1710 | -8% | -0% | 1616 | -11% | -2% | 1429 | -12% | -2% | 9% of 1710 | +56420% |
