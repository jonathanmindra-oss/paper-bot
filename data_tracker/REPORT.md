# Coin tracker

Updated 2026-12-03 18:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3930 (each once, at first sight)
- Scam filter: 2779 pass, 1151 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 605 | 590 | -5% | -22% | 546 | -39% | -56% | 386 | -50% | -70% | 33% of 594 | +89% |
| jup_trend | 1796 | 1779 | -9% | -0% | 1743 | -11% | -2% | 1509 | -14% | -3% | 9% of 1779 | +52312% |
| soltracker | 1643 | 1613 | -11% | -51% | 1508 | -18% | -59% | 1181 | -33% | -63% | 12% of 1613 | +131% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3930 | 3868 | -9% | -6% | 3683 | -16% | -26% | 2986 | -24% | -36% | 13% of 3872 | +24820% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1151 | 1135 | -2% | -1% | 1092 | -24% | -8% | 904 | -23% | -12% | 16% of 1135 | +83524% |
| pass | 2779 | 2733 | -12% | -11% | 2591 | -13% | -34% | 2082 | -25% | -44% | 12% of 2737 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2071 | 2033 | -12% | -51% | 1904 | -23% | -60% | 1464 | -37% | -64% | 15% of 2034 | +121% |
| yes | 1859 | 1835 | -6% | -0% | 1779 | -10% | -2% | 1522 | -12% | -2% | 12% of 1838 | +51254% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2120 | 2075 | -10% | -46% | 1940 | -21% | -58% | 1477 | -35% | -63% | 17% of 2079 | +120% |
| yes | 1796 | 1779 | -9% | -0% | 1743 | -11% | -2% | 1509 | -14% | -3% | 9% of 1779 | +52312% |
