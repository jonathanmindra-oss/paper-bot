# Coin tracker

Updated 2026-12-03 12:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3661 (each once, at first sight)
- Scam filter: 2576 pass, 1085 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 543 | 528 | -4% | -28% | 487 | -43% | -58% | 335 | -46% | -68% | 32% of 532 | +89% |
| jup_trend | 1739 | 1727 | -8% | -0% | 1678 | -11% | -2% | 1445 | -13% | -2% | 9% of 1727 | +54337% |
| soltracker | 1492 | 1473 | -10% | -50% | 1406 | -16% | -59% | 1021 | -31% | -62% | 12% of 1473 | +137% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3661 | 3617 | -9% | -6% | 3462 | -16% | -24% | 2722 | -22% | -28% | 13% of 3621 | +26401% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1085 | 1075 | +0% | -1% | 1026 | -23% | -6% | 833 | -20% | -9% | 15% of 1075 | +88892% |
| pass | 2576 | 2542 | -12% | -10% | 2436 | -13% | -33% | 1889 | -23% | -38% | 12% of 2546 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1883 | 1855 | -11% | -50% | 1764 | -22% | -61% | 1267 | -35% | -64% | 15% of 1856 | +126% |
| yes | 1778 | 1762 | -6% | -0% | 1698 | -10% | -2% | 1455 | -11% | -2% | 11% of 1765 | +53697% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1922 | 1890 | -9% | -46% | 1784 | -20% | -58% | 1277 | -33% | -62% | 17% of 1894 | +124% |
| yes | 1739 | 1727 | -8% | -0% | 1678 | -11% | -2% | 1445 | -13% | -2% | 9% of 1727 | +54337% |
