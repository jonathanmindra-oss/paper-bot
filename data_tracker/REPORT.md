# Coin tracker

Updated 2026-12-04 11:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4510 (each once, at first sight)
- Scam filter: 3234 pass, 1276 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 723 | 712 | -5% | -10% | 673 | -34% | -42% | 533 | -50% | -70% | 34% of 716 | +76% |
| jup_trend | 1929 | 1923 | -10% | -1% | 1904 | -14% | -3% | 1729 | -16% | -4% | 9% of 1923 | +47893% |
| soltracker | 1978 | 1957 | -11% | -50% | 1874 | -19% | -60% | 1473 | -37% | -63% | 13% of 1958 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4510 | 4472 | -10% | -7% | 4331 | -18% | -31% | 3624 | -28% | -44% | 14% of 4477 | +21120% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1276 | 1267 | -3% | -1% | 1234 | -25% | -9% | 1078 | -27% | -18% | 16% of 1267 | +73918% |
| pass | 3234 | 3205 | -12% | -11% | 3097 | -15% | -38% | 2546 | -29% | -49% | 14% of 3210 | +83% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2486 | 2460 | -12% | -48% | 2350 | -23% | -60% | 1859 | -41% | -65% | 15% of 2462 | +120% |
| yes | 2024 | 2012 | -7% | -0% | 1981 | -11% | -2% | 1765 | -15% | -4% | 13% of 2015 | +46032% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2567 | 2535 | -10% | -42% | 2413 | -21% | -57% | 1895 | -39% | -63% | 18% of 2540 | +118% |
| yes | 1929 | 1923 | -10% | -1% | 1904 | -14% | -3% | 1729 | -16% | -4% | 9% of 1923 | +47893% |
