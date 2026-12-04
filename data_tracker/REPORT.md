# Coin tracker

Updated 2026-12-04 12:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4513 (each once, at first sight)
- Scam filter: 3237 pass, 1276 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 725 | 714 | -5% | -10% | 674 | -34% | -42% | 535 | -50% | -69% | 34% of 718 | +76% |
| jup_trend | 1930 | 1924 | -10% | -1% | 1906 | -14% | -3% | 1731 | -16% | -4% | 9% of 1924 | +47842% |
| soltracker | 1978 | 1957 | -11% | -50% | 1874 | -19% | -60% | 1485 | -37% | -63% | 13% of 1958 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4513 | 4475 | -10% | -7% | 4334 | -18% | -31% | 3640 | -28% | -44% | 14% of 4480 | +21106% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1276 | 1268 | -3% | -1% | 1234 | -25% | -9% | 1082 | -27% | -18% | 16% of 1268 | +73918% |
| pass | 3237 | 3207 | -12% | -11% | 3100 | -15% | -38% | 2558 | -29% | -49% | 14% of 3212 | +83% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2488 | 2460 | -12% | -48% | 2353 | -23% | -60% | 1873 | -41% | -65% | 15% of 2462 | +120% |
| yes | 2025 | 2015 | -7% | -0% | 1981 | -11% | -2% | 1767 | -15% | -4% | 13% of 2018 | +46032% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2569 | 2537 | -10% | -42% | 2414 | -21% | -57% | 1909 | -39% | -63% | 18% of 2542 | +118% |
| yes | 1930 | 1924 | -10% | -1% | 1906 | -14% | -3% | 1731 | -16% | -4% | 9% of 1924 | +47842% |
