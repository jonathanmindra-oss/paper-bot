# Coin tracker

Updated 2026-12-03 13:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3707 (each once, at first sight)
- Scam filter: 2608 pass, 1099 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 562 | 541 | -4% | -26% | 496 | -44% | -59% | 346 | -47% | -68% | 32% of 545 | +89% |
| jup_trend | 1745 | 1740 | -8% | -0% | 1700 | -11% | -2% | 1454 | -13% | -2% | 9% of 1740 | +53634% |
| soltracker | 1514 | 1492 | -10% | -50% | 1423 | -16% | -59% | 1063 | -32% | -62% | 12% of 1492 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3707 | 3660 | -9% | -6% | 3509 | -16% | -24% | 2781 | -23% | -30% | 13% of 3664 | +26047% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1099 | 1085 | -0% | -1% | 1043 | -23% | -7% | 849 | -21% | -10% | 15% of 1085 | +87444% |
| pass | 2608 | 2575 | -12% | -10% | 2466 | -13% | -33% | 1932 | -24% | -40% | 12% of 2579 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1918 | 1883 | -12% | -50% | 1784 | -22% | -61% | 1317 | -36% | -64% | 15% of 1884 | +125% |
| yes | 1789 | 1777 | -6% | -0% | 1725 | -10% | -2% | 1464 | -11% | -2% | 11% of 1780 | +52857% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1962 | 1920 | -9% | -46% | 1809 | -21% | -58% | 1327 | -34% | -62% | 17% of 1924 | +123% |
| yes | 1745 | 1740 | -8% | -0% | 1700 | -11% | -2% | 1454 | -13% | -2% | 9% of 1740 | +53634% |
