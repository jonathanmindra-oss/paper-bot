# Coin tracker

Updated 2026-12-04 11:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4494 (each once, at first sight)
- Scam filter: 3223 pass, 1271 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 722 | 708 | -4% | -10% | 669 | -35% | -43% | 528 | -50% | -69% | 34% of 712 | +76% |
| jup_trend | 1924 | 1921 | -10% | -1% | 1901 | -13% | -3% | 1727 | -16% | -4% | 9% of 1921 | +47968% |
| soltracker | 1968 | 1945 | -11% | -50% | 1867 | -19% | -60% | 1473 | -37% | -63% | 13% of 1946 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4494 | 4454 | -10% | -7% | 4317 | -18% | -31% | 3617 | -28% | -44% | 14% of 4459 | +21189% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1271 | 1261 | -3% | -1% | 1233 | -25% | -9% | 1075 | -27% | -18% | 16% of 1261 | +73978% |
| pass | 3223 | 3193 | -12% | -11% | 3084 | -15% | -37% | 2542 | -29% | -49% | 14% of 3198 | +83% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2475 | 2446 | -12% | -48% | 2341 | -23% | -60% | 1855 | -41% | -65% | 15% of 2448 | +120% |
| yes | 2019 | 2008 | -7% | -0% | 1976 | -11% | -2% | 1762 | -15% | -4% | 13% of 2011 | +46149% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2556 | 2519 | -10% | -43% | 2402 | -21% | -57% | 1890 | -39% | -63% | 18% of 2524 | +118% |
| yes | 1924 | 1921 | -10% | -1% | 1901 | -13% | -3% | 1727 | -16% | -4% | 9% of 1921 | +47968% |
