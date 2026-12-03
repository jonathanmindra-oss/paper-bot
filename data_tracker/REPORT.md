# Coin tracker

Updated 2026-12-03 14:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3751 (each once, at first sight)
- Scam filter: 2634 pass, 1117 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 575 | 560 | -5% | -26% | 503 | -40% | -57% | 350 | -47% | -69% | 32% of 564 | +91% |
| jup_trend | 1752 | 1746 | -8% | -0% | 1709 | -11% | -2% | 1464 | -13% | -2% | 9% of 1746 | +53352% |
| soltracker | 1538 | 1514 | -11% | -50% | 1440 | -16% | -59% | 1079 | -32% | -62% | 12% of 1514 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3751 | 3706 | -9% | -6% | 3542 | -16% | -24% | 2808 | -23% | -31% | 13% of 3710 | +25806% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1117 | 1100 | -1% | -1% | 1055 | -23% | -7% | 854 | -21% | -10% | 15% of 1100 | +86451% |
| pass | 2634 | 2606 | -12% | -10% | 2487 | -13% | -33% | 1954 | -24% | -41% | 12% of 2610 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1948 | 1919 | -12% | -50% | 1806 | -22% | -61% | 1337 | -36% | -64% | 15% of 1920 | +124% |
| yes | 1803 | 1787 | -6% | -0% | 1736 | -10% | -2% | 1471 | -11% | -2% | 11% of 1790 | +52523% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1999 | 1960 | -10% | -46% | 1833 | -20% | -58% | 1344 | -34% | -62% | 17% of 1964 | +123% |
| yes | 1752 | 1746 | -8% | -0% | 1709 | -11% | -2% | 1464 | -13% | -2% | 9% of 1746 | +53352% |
