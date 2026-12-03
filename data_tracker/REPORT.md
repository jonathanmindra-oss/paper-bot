# Coin tracker

Updated 2026-12-03 11:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3620 (each once, at first sight)
- Scam filter: 2546 pass, 1074 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 531 | 520 | -4% | -28% | 480 | -44% | -60% | 324 | -46% | -67% | 32% of 524 | +88% |
| jup_trend | 1727 | 1722 | -8% | -0% | 1624 | -11% | -2% | 1437 | -12% | -2% | 9% of 1722 | +56142% |
| soltracker | 1473 | 1459 | -10% | -50% | 1383 | -15% | -59% | 1002 | -31% | -62% | 12% of 1459 | +138% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3620 | 3590 | -9% | -6% | 3381 | -16% | -25% | 2687 | -22% | -27% | 13% of 3594 | +27032% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1074 | 1068 | -0% | -1% | 1005 | -23% | -6% | 818 | -20% | -8% | 15% of 1068 | +90748% |
| pass | 2546 | 2522 | -12% | -10% | 2376 | -13% | -34% | 1869 | -23% | -37% | 12% of 2526 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1855 | 1836 | -11% | -50% | 1737 | -21% | -61% | 1242 | -35% | -64% | 15% of 1837 | +126% |
| yes | 1765 | 1754 | -6% | -0% | 1644 | -10% | -2% | 1445 | -11% | -2% | 11% of 1757 | +55459% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1893 | 1868 | -9% | -46% | 1757 | -20% | -58% | 1250 | -33% | -62% | 17% of 1872 | +125% |
| yes | 1727 | 1722 | -8% | -0% | 1624 | -11% | -2% | 1437 | -12% | -2% | 9% of 1722 | +56142% |
