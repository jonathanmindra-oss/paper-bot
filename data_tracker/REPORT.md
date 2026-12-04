# Coin tracker

Updated 2026-12-04 12:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4524 (each once, at first sight)
- Scam filter: 3246 pass, 1278 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 727 | 717 | -5% | -10% | 675 | -34% | -42% | 537 | -50% | -69% | 34% of 721 | +76% |
| jup_trend | 1930 | 1924 | -10% | -1% | 1907 | -14% | -3% | 1738 | -16% | -4% | 9% of 1924 | +47817% |
| soltracker | 1988 | 1967 | -11% | -50% | 1879 | -19% | -60% | 1485 | -37% | -63% | 13% of 1968 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4524 | 4488 | -10% | -7% | 4341 | -18% | -31% | 3649 | -28% | -44% | 14% of 4493 | +21072% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1278 | 1271 | -3% | -1% | 1236 | -25% | -9% | 1083 | -27% | -18% | 16% of 1271 | +73798% |
| pass | 3246 | 3217 | -12% | -11% | 3105 | -15% | -38% | 2566 | -29% | -49% | 14% of 3222 | +83% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2498 | 2473 | -12% | -48% | 2358 | -23% | -60% | 1875 | -41% | -65% | 15% of 2475 | +120% |
| yes | 2026 | 2015 | -7% | -0% | 1983 | -11% | -2% | 1774 | -15% | -4% | 13% of 2018 | +45986% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2580 | 2550 | -10% | -42% | 2420 | -21% | -57% | 1911 | -39% | -63% | 18% of 2555 | +117% |
| yes | 1930 | 1924 | -10% | -1% | 1907 | -14% | -3% | 1738 | -16% | -4% | 9% of 1924 | +47817% |
