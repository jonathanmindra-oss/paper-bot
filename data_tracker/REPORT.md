# Coin tracker

Updated 2026-12-04 14:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4563 (each once, at first sight)
- Scam filter: 3276 pass, 1287 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 747 | 728 | -5% | -10% | 694 | -33% | -38% | 570 | -49% | -68% | 34% of 732 | +74% |
| jup_trend | 1935 | 1932 | -10% | -1% | 1915 | -14% | -3% | 1747 | -16% | -4% | 9% of 1932 | +47618% |
| soltracker | 2003 | 1998 | -11% | -50% | 1910 | -20% | -60% | 1528 | -38% | -63% | 13% of 1999 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4563 | 4536 | -10% | -7% | 4399 | -18% | -31% | 3731 | -29% | -45% | 14% of 4541 | +20795% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1287 | 1282 | -3% | -1% | 1250 | -25% | -10% | 1109 | -28% | -20% | 16% of 1282 | +72975% |
| pass | 3276 | 3254 | -13% | -12% | 3149 | -15% | -38% | 2622 | -29% | -49% | 14% of 3259 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2526 | 2507 | -12% | -48% | 2403 | -23% | -60% | 1937 | -41% | -65% | 15% of 2509 | +120% |
| yes | 2037 | 2029 | -7% | -0% | 1996 | -12% | -2% | 1794 | -15% | -4% | 14% of 2032 | +45687% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2614 | 2590 | -10% | -42% | 2470 | -21% | -57% | 1984 | -39% | -63% | 18% of 2595 | +117% |
| yes | 1935 | 1932 | -10% | -1% | 1915 | -14% | -3% | 1747 | -16% | -4% | 9% of 1932 | +47618% |
