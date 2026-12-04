# Coin tracker

Updated 2026-12-04 16:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4691 (each once, at first sight)
- Scam filter: 3370 pass, 1321 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 793 | 769 | -6% | -9% | 712 | -32% | -37% | 586 | -48% | -67% | 33% of 773 | +73% |
| jup_trend | 1957 | 1950 | -10% | -1% | 1924 | -14% | -3% | 1765 | -17% | -4% | 10% of 1950 | +47395% |
| soltracker | 2069 | 2033 | -12% | -50% | 1958 | -20% | -59% | 1588 | -39% | -64% | 13% of 2034 | +131% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4691 | 4626 | -10% | -7% | 4474 | -18% | -32% | 3825 | -29% | -46% | 15% of 4631 | +20448% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1321 | 1311 | -4% | -1% | 1267 | -26% | -10% | 1129 | -28% | -21% | 16% of 1311 | +71997% |
| pass | 3370 | 3315 | -13% | -12% | 3207 | -15% | -38% | 2696 | -30% | -50% | 14% of 3320 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2622 | 2573 | -13% | -48% | 2461 | -24% | -60% | 2003 | -42% | -65% | 15% of 2575 | +118% |
| yes | 2069 | 2053 | -7% | -0% | 2013 | -12% | -2% | 1822 | -16% | -4% | 14% of 2056 | +45301% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2720 | 2662 | -11% | -42% | 2536 | -21% | -57% | 2060 | -40% | -63% | 18% of 2667 | +116% |
| yes | 1957 | 1950 | -10% | -1% | 1924 | -14% | -3% | 1765 | -17% | -4% | 10% of 1950 | +47395% |
