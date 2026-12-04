# Coin tracker

Updated 2026-12-04 16:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4690 (each once, at first sight)
- Scam filter: 3369 pass, 1321 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 793 | 768 | -6% | -9% | 712 | -32% | -37% | 586 | -48% | -67% | 33% of 772 | +73% |
| jup_trend | 1956 | 1949 | -10% | -1% | 1923 | -14% | -3% | 1765 | -17% | -4% | 10% of 1949 | +47420% |
| soltracker | 2069 | 2033 | -12% | -50% | 1958 | -20% | -59% | 1588 | -39% | -64% | 13% of 2034 | +131% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4690 | 4624 | -10% | -7% | 4473 | -18% | -32% | 3825 | -29% | -46% | 15% of 4629 | +20452% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1321 | 1310 | -4% | -1% | 1267 | -26% | -10% | 1129 | -28% | -21% | 16% of 1310 | +71997% |
| pass | 3369 | 3314 | -13% | -12% | 3206 | -15% | -38% | 2696 | -30% | -50% | 14% of 3319 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2621 | 2571 | -13% | -48% | 2461 | -24% | -60% | 2003 | -42% | -65% | 15% of 2573 | +118% |
| yes | 2069 | 2053 | -7% | -0% | 2012 | -12% | -2% | 1822 | -16% | -4% | 14% of 2056 | +45323% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2720 | 2661 | -11% | -42% | 2536 | -21% | -57% | 2060 | -40% | -63% | 18% of 2666 | +116% |
| yes | 1956 | 1949 | -10% | -1% | 1923 | -14% | -3% | 1765 | -17% | -4% | 10% of 1949 | +47420% |
