# Coin tracker

Updated 2026-12-03 13:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3706 (each once, at first sight)
- Scam filter: 2607 pass, 1099 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 561 | 540 | -4% | -27% | 496 | -44% | -59% | 346 | -47% | -68% | 32% of 544 | +89% |
| jup_trend | 1745 | 1740 | -8% | -0% | 1700 | -11% | -2% | 1454 | -13% | -2% | 9% of 1740 | +53634% |
| soltracker | 1514 | 1492 | -10% | -50% | 1423 | -16% | -59% | 1063 | -32% | -62% | 12% of 1492 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3706 | 3659 | -9% | -6% | 3509 | -16% | -24% | 2781 | -23% | -30% | 13% of 3663 | +26047% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1099 | 1085 | -0% | -1% | 1043 | -23% | -7% | 849 | -21% | -10% | 15% of 1085 | +87444% |
| pass | 2607 | 2574 | -12% | -10% | 2466 | -13% | -33% | 1932 | -24% | -40% | 12% of 2578 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1917 | 1883 | -12% | -50% | 1784 | -22% | -61% | 1317 | -36% | -64% | 15% of 1884 | +125% |
| yes | 1789 | 1776 | -6% | -0% | 1725 | -10% | -2% | 1464 | -11% | -2% | 11% of 1779 | +52857% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1961 | 1919 | -9% | -46% | 1809 | -21% | -58% | 1327 | -34% | -62% | 17% of 1923 | +123% |
| yes | 1745 | 1740 | -8% | -0% | 1700 | -11% | -2% | 1454 | -13% | -2% | 9% of 1740 | +53634% |
