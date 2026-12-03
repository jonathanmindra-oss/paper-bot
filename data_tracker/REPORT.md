# Coin tracker

Updated 2026-12-03 12:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3648 (each once, at first sight)
- Scam filter: 2566 pass, 1082 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 540 | 526 | -4% | -28% | 484 | -44% | -60% | 333 | -47% | -68% | 32% of 530 | +88% |
| jup_trend | 1734 | 1727 | -8% | -0% | 1665 | -11% | -2% | 1445 | -13% | -2% | 9% of 1727 | +54760% |
| soltracker | 1485 | 1466 | -10% | -50% | 1395 | -15% | -59% | 1021 | -31% | -62% | 12% of 1466 | +137% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3648 | 3608 | -9% | -6% | 3437 | -16% | -24% | 2720 | -22% | -28% | 13% of 3612 | +26592% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1082 | 1072 | +0% | -1% | 1017 | -23% | -6% | 832 | -20% | -9% | 15% of 1072 | +89678% |
| pass | 2566 | 2536 | -12% | -10% | 2420 | -13% | -33% | 1888 | -23% | -38% | 12% of 2540 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1875 | 1847 | -11% | -50% | 1752 | -22% | -61% | 1266 | -35% | -64% | 15% of 1848 | +126% |
| yes | 1773 | 1761 | -6% | -0% | 1685 | -10% | -2% | 1454 | -11% | -2% | 11% of 1764 | +54111% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1914 | 1881 | -9% | -46% | 1772 | -20% | -58% | 1275 | -33% | -62% | 17% of 1885 | +125% |
| yes | 1734 | 1727 | -8% | -0% | 1665 | -11% | -2% | 1445 | -13% | -2% | 9% of 1727 | +54760% |
