# Coin tracker

Updated 2026-12-04 12:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4534 (each once, at first sight)
- Scam filter: 3254 pass, 1280 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 730 | 719 | -5% | -10% | 678 | -34% | -42% | 543 | -50% | -69% | 34% of 723 | +75% |
| jup_trend | 1932 | 1929 | -10% | -1% | 1908 | -14% | -3% | 1741 | -16% | -4% | 9% of 1929 | +47792% |
| soltracker | 1993 | 1977 | -11% | -50% | 1892 | -19% | -59% | 1492 | -38% | -63% | 13% of 1978 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4534 | 4505 | -10% | -7% | 4358 | -18% | -31% | 3663 | -28% | -44% | 14% of 4510 | +20990% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1280 | 1276 | -3% | -1% | 1239 | -25% | -9% | 1085 | -27% | -18% | 16% of 1276 | +73620% |
| pass | 3254 | 3229 | -13% | -11% | 3119 | -15% | -38% | 2578 | -29% | -49% | 14% of 3234 | +83% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2503 | 2484 | -12% | -48% | 2374 | -23% | -60% | 1886 | -41% | -65% | 15% of 2486 | +119% |
| yes | 2031 | 2021 | -7% | -0% | 1984 | -11% | -2% | 1777 | -15% | -4% | 13% of 2024 | +45963% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2588 | 2562 | -10% | -42% | 2436 | -21% | -57% | 1922 | -39% | -63% | 18% of 2567 | +117% |
| yes | 1932 | 1929 | -10% | -1% | 1908 | -14% | -3% | 1741 | -16% | -4% | 9% of 1929 | +47792% |
