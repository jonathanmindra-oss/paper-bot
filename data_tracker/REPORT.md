# Coin tracker

Updated 2026-12-03 11:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3612 (each once, at first sight)
- Scam filter: 2540 pass, 1072 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 530 | 520 | -4% | -28% | 478 | -44% | -61% | 324 | -46% | -67% | 32% of 524 | +88% |
| jup_trend | 1727 | 1721 | -8% | -0% | 1621 | -11% | -2% | 1435 | -12% | -2% | 9% of 1721 | +56246% |
| soltracker | 1466 | 1452 | -10% | -50% | 1376 | -15% | -59% | 1002 | -31% | -62% | 12% of 1452 | +138% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3612 | 3582 | -9% | -6% | 3370 | -16% | -25% | 2685 | -22% | -27% | 13% of 3586 | +27120% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1072 | 1066 | -0% | -1% | 1000 | -23% | -6% | 818 | -20% | -8% | 15% of 1066 | +91202% |
| pass | 2540 | 2516 | -12% | -10% | 2370 | -13% | -34% | 1867 | -23% | -37% | 12% of 2520 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1848 | 1829 | -11% | -50% | 1730 | -21% | -61% | 1242 | -35% | -64% | 15% of 1830 | +127% |
| yes | 1764 | 1753 | -6% | -0% | 1640 | -10% | -2% | 1443 | -10% | -2% | 11% of 1756 | +55595% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1885 | 1861 | -9% | -46% | 1749 | -20% | -58% | 1250 | -33% | -62% | 17% of 1865 | +126% |
| yes | 1727 | 1721 | -8% | -0% | 1621 | -11% | -2% | 1435 | -12% | -2% | 9% of 1721 | +56246% |
