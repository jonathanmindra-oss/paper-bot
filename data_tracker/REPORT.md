# Coin tracker

Updated 2026-12-04 12:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4527 (each once, at first sight)
- Scam filter: 3248 pass, 1279 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 728 | 718 | -5% | -10% | 677 | -34% | -42% | 540 | -50% | -69% | 34% of 722 | +75% |
| jup_trend | 1932 | 1928 | -10% | -1% | 1908 | -14% | -3% | 1740 | -16% | -4% | 9% of 1928 | +47792% |
| soltracker | 1988 | 1967 | -11% | -50% | 1879 | -19% | -60% | 1492 | -38% | -63% | 13% of 1968 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4527 | 4493 | -10% | -7% | 4344 | -18% | -31% | 3659 | -28% | -44% | 14% of 4498 | +21057% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1279 | 1273 | -3% | -1% | 1237 | -25% | -9% | 1085 | -27% | -18% | 16% of 1273 | +73739% |
| pass | 3248 | 3220 | -12% | -11% | 3107 | -15% | -38% | 2574 | -29% | -49% | 14% of 3225 | +83% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2498 | 2473 | -12% | -48% | 2360 | -23% | -60% | 1883 | -41% | -65% | 15% of 2475 | +120% |
| yes | 2029 | 2020 | -7% | -0% | 1984 | -11% | -2% | 1776 | -15% | -4% | 13% of 2023 | +45963% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2581 | 2551 | -10% | -42% | 2422 | -21% | -57% | 1919 | -39% | -63% | 18% of 2556 | +117% |
| yes | 1932 | 1928 | -10% | -1% | 1908 | -14% | -3% | 1740 | -16% | -4% | 9% of 1928 | +47792% |
