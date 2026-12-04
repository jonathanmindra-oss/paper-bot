# Coin tracker

Updated 2026-12-04 15:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4625 (each once, at first sight)
- Scam filter: 3318 pass, 1307 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 769 | 744 | -5% | -9% | 703 | -33% | -38% | 577 | -49% | -68% | 34% of 748 | +73% |
| jup_trend | 1948 | 1935 | -10% | -1% | 1919 | -14% | -3% | 1757 | -16% | -4% | 10% of 1935 | +47519% |
| soltracker | 2034 | 2010 | -12% | -50% | 1935 | -20% | -60% | 1549 | -38% | -64% | 13% of 2011 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4625 | 4567 | -10% | -7% | 4437 | -18% | -32% | 3769 | -29% | -45% | 15% of 4572 | +20618% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1307 | 1290 | -3% | -1% | 1257 | -26% | -10% | 1122 | -28% | -21% | 16% of 1290 | +72568% |
| pass | 3318 | 3277 | -13% | -12% | 3180 | -15% | -38% | 2647 | -29% | -50% | 14% of 3282 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2572 | 2533 | -13% | -48% | 2431 | -24% | -60% | 1961 | -41% | -65% | 15% of 2535 | +119% |
| yes | 2053 | 2034 | -7% | -0% | 2006 | -12% | -2% | 1808 | -15% | -4% | 14% of 2037 | +45459% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2663 | 2618 | -10% | -42% | 2504 | -21% | -57% | 2012 | -40% | -63% | 18% of 2623 | +116% |
| yes | 1948 | 1935 | -10% | -1% | 1919 | -14% | -3% | 1757 | -16% | -4% | 10% of 1935 | +47519% |
