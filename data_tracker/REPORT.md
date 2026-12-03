# Coin tracker

Updated 2026-12-03 16:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3801 (each once, at first sight)
- Scam filter: 2677 pass, 1124 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 585 | 576 | -5% | -25% | 520 | -40% | -56% | 365 | -49% | -70% | 33% of 580 | +89% |
| jup_trend | 1758 | 1753 | -8% | -0% | 1722 | -11% | -2% | 1484 | -14% | -3% | 9% of 1753 | +52949% |
| soltracker | 1572 | 1549 | -11% | -51% | 1459 | -17% | -59% | 1119 | -33% | -62% | 12% of 1549 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3801 | 3764 | -9% | -6% | 3590 | -16% | -24% | 2880 | -24% | -33% | 13% of 3768 | +25461% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1124 | 1121 | -1% | -1% | 1068 | -23% | -7% | 879 | -22% | -11% | 16% of 1121 | +85399% |
| pass | 2677 | 2643 | -13% | -10% | 2522 | -13% | -34% | 2001 | -25% | -42% | 12% of 2647 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1985 | 1961 | -12% | -51% | 1836 | -22% | -61% | 1386 | -37% | -64% | 15% of 1962 | +123% |
| yes | 1816 | 1803 | -6% | -0% | 1754 | -10% | -2% | 1494 | -12% | -2% | 11% of 1806 | +51984% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2043 | 2011 | -10% | -46% | 1868 | -21% | -58% | 1396 | -35% | -62% | 17% of 2015 | +122% |
| yes | 1758 | 1753 | -8% | -0% | 1722 | -11% | -2% | 1484 | -14% | -3% | 9% of 1753 | +52949% |
