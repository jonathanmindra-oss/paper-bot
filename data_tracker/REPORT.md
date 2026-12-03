# Coin tracker

Updated 2026-12-03 12:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3653 (each once, at first sight)
- Scam filter: 2570 pass, 1083 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 541 | 527 | -4% | -28% | 486 | -44% | -59% | 334 | -47% | -68% | 32% of 531 | +88% |
| jup_trend | 1738 | 1727 | -8% | -0% | 1672 | -11% | -2% | 1445 | -13% | -2% | 9% of 1727 | +54531% |
| soltracker | 1485 | 1473 | -10% | -50% | 1395 | -15% | -59% | 1021 | -31% | -62% | 12% of 1473 | +137% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3653 | 3616 | -9% | -6% | 3446 | -16% | -24% | 2721 | -22% | -28% | 13% of 3620 | +26523% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1083 | 1074 | +0% | -1% | 1020 | -23% | -6% | 832 | -20% | -9% | 15% of 1074 | +89414% |
| pass | 2570 | 2542 | -12% | -10% | 2426 | -13% | -33% | 1889 | -23% | -38% | 12% of 2546 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1876 | 1854 | -11% | -50% | 1753 | -22% | -61% | 1266 | -35% | -64% | 15% of 1855 | +126% |
| yes | 1777 | 1762 | -6% | -0% | 1693 | -10% | -2% | 1455 | -11% | -2% | 11% of 1765 | +53855% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1915 | 1889 | -9% | -46% | 1774 | -20% | -58% | 1276 | -33% | -62% | 17% of 1893 | +125% |
| yes | 1738 | 1727 | -8% | -0% | 1672 | -11% | -2% | 1445 | -13% | -2% | 9% of 1727 | +54531% |
