# Coin tracker

Updated 2026-12-03 14:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3752 (each once, at first sight)
- Scam filter: 2635 pass, 1117 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 576 | 565 | -5% | -25% | 504 | -40% | -56% | 351 | -47% | -69% | 32% of 569 | +91% |
| jup_trend | 1752 | 1746 | -8% | -0% | 1709 | -11% | -2% | 1464 | -13% | -2% | 9% of 1746 | +53352% |
| soltracker | 1538 | 1514 | -11% | -50% | 1440 | -16% | -59% | 1079 | -32% | -62% | 12% of 1514 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3752 | 3711 | -9% | -6% | 3543 | -16% | -24% | 2809 | -23% | -31% | 13% of 3715 | +25798% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1117 | 1101 | -1% | -1% | 1055 | -23% | -7% | 855 | -21% | -10% | 15% of 1101 | +86451% |
| pass | 2635 | 2610 | -12% | -10% | 2488 | -13% | -33% | 1954 | -24% | -41% | 12% of 2614 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1949 | 1920 | -12% | -50% | 1806 | -22% | -61% | 1337 | -36% | -64% | 15% of 1921 | +124% |
| yes | 1803 | 1791 | -6% | -0% | 1737 | -10% | -2% | 1472 | -11% | -2% | 11% of 1794 | +52492% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2000 | 1965 | -10% | -46% | 1834 | -20% | -58% | 1345 | -34% | -62% | 17% of 1969 | +123% |
| yes | 1752 | 1746 | -8% | -0% | 1709 | -11% | -2% | 1464 | -13% | -2% | 9% of 1746 | +53352% |
