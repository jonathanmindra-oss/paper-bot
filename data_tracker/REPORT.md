# Coin tracker

Updated 2026-12-04 12:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4513 (each once, at first sight)
- Scam filter: 3237 pass, 1276 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 725 | 716 | -5% | -10% | 675 | -34% | -42% | 536 | -50% | -69% | 34% of 720 | +76% |
| jup_trend | 1930 | 1924 | -10% | -1% | 1906 | -14% | -3% | 1734 | -16% | -4% | 9% of 1924 | +47842% |
| soltracker | 1978 | 1967 | -11% | -50% | 1879 | -19% | -60% | 1485 | -37% | -63% | 13% of 1968 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4513 | 4487 | -10% | -7% | 4340 | -18% | -31% | 3644 | -28% | -44% | 14% of 4492 | +21077% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1276 | 1271 | -3% | -1% | 1235 | -25% | -9% | 1082 | -27% | -18% | 16% of 1271 | +73858% |
| pass | 3237 | 3216 | -12% | -11% | 3105 | -15% | -38% | 2562 | -29% | -49% | 14% of 3221 | +83% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2488 | 2472 | -12% | -48% | 2358 | -23% | -60% | 1874 | -41% | -65% | 15% of 2474 | +120% |
| yes | 2025 | 2015 | -7% | -0% | 1982 | -11% | -2% | 1770 | -15% | -4% | 13% of 2018 | +46009% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2569 | 2549 | -10% | -42% | 2420 | -21% | -57% | 1910 | -39% | -63% | 18% of 2554 | +117% |
| yes | 1930 | 1924 | -10% | -1% | 1906 | -14% | -3% | 1734 | -16% | -4% | 9% of 1924 | +47842% |
