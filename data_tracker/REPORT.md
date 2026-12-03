# Coin tracker

Updated 2026-12-03 11:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3621 (each once, at first sight)
- Scam filter: 2546 pass, 1075 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 532 | 521 | -4% | -28% | 480 | -44% | -60% | 326 | -46% | -67% | 32% of 525 | +88% |
| jup_trend | 1727 | 1725 | -8% | -0% | 1624 | -11% | -2% | 1438 | -12% | -2% | 9% of 1725 | +56142% |
| soltracker | 1473 | 1459 | -10% | -50% | 1383 | -15% | -59% | 1011 | -31% | -62% | 12% of 1459 | +138% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3621 | 3594 | -9% | -6% | 3381 | -16% | -25% | 2698 | -22% | -27% | 13% of 3598 | +27032% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1075 | 1069 | -0% | -1% | 1005 | -23% | -6% | 822 | -20% | -9% | 15% of 1069 | +90748% |
| pass | 2546 | 2525 | -12% | -10% | 2376 | -13% | -34% | 1876 | -23% | -37% | 12% of 2529 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1856 | 1837 | -11% | -50% | 1737 | -21% | -61% | 1253 | -35% | -64% | 15% of 1838 | +126% |
| yes | 1765 | 1757 | -6% | -0% | 1644 | -10% | -2% | 1445 | -11% | -2% | 11% of 1760 | +55459% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1894 | 1869 | -9% | -46% | 1757 | -20% | -58% | 1260 | -33% | -62% | 17% of 1873 | +125% |
| yes | 1727 | 1725 | -8% | -0% | 1624 | -11% | -2% | 1438 | -12% | -2% | 9% of 1725 | +56142% |
