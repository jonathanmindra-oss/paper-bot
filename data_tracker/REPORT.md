# Coin tracker

Updated 2026-12-03 10:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3602 (each once, at first sight)
- Scam filter: 2533 pass, 1069 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 528 | 513 | -4% | -28% | 472 | -45% | -62% | 323 | -46% | -67% | 32% of 517 | +88% |
| jup_trend | 1726 | 1712 | -8% | -0% | 1616 | -11% | -2% | 1434 | -12% | -2% | 9% of 1712 | +56420% |
| soltracker | 1459 | 1448 | -10% | -50% | 1376 | -15% | -59% | 988 | -30% | -62% | 12% of 1448 | +138% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3602 | 3563 | -9% | -6% | 3359 | -16% | -25% | 2669 | -22% | -26% | 13% of 3567 | +27209% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1069 | 1061 | -0% | -1% | 997 | -23% | -6% | 809 | -19% | -7% | 15% of 1061 | +91476% |
| pass | 2533 | 2502 | -12% | -10% | 2362 | -13% | -34% | 1860 | -23% | -37% | 12% of 2506 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1840 | 1821 | -11% | -50% | 1725 | -21% | -61% | 1228 | -35% | -64% | 15% of 1822 | +127% |
| yes | 1762 | 1742 | -6% | -0% | 1634 | -10% | -2% | 1441 | -10% | -2% | 11% of 1745 | +55799% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1876 | 1851 | -9% | -46% | 1743 | -20% | -58% | 1235 | -32% | -62% | 17% of 1855 | +126% |
| yes | 1726 | 1712 | -8% | -0% | 1616 | -11% | -2% | 1434 | -12% | -2% | 9% of 1712 | +56420% |
