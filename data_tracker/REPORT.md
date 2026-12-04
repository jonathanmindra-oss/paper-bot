# Coin tracker

Updated 2026-12-04 09:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4441 (each once, at first sight)
- Scam filter: 3184 pass, 1257 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 707 | 696 | -5% | -11% | 656 | -35% | -45% | 517 | -50% | -70% | 34% of 700 | +77% |
| jup_trend | 1919 | 1916 | -10% | -1% | 1887 | -13% | -3% | 1715 | -16% | -4% | 9% of 1916 | +48324% |
| soltracker | 1935 | 1916 | -11% | -51% | 1836 | -18% | -60% | 1452 | -37% | -63% | 13% of 1917 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4441 | 4408 | -10% | -7% | 4260 | -17% | -31% | 3573 | -28% | -43% | 14% of 4413 | +21472% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1257 | 1250 | -3% | -1% | 1222 | -25% | -9% | 1065 | -27% | -17% | 16% of 1250 | +74643% |
| pass | 3184 | 3158 | -12% | -12% | 3038 | -14% | -37% | 2508 | -28% | -48% | 14% of 3163 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2432 | 2410 | -12% | -49% | 2303 | -23% | -60% | 1827 | -40% | -65% | 15% of 2412 | +122% |
| yes | 2009 | 1998 | -7% | -0% | 1957 | -11% | -2% | 1746 | -15% | -4% | 13% of 2001 | +46597% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2508 | 2478 | -10% | -44% | 2359 | -21% | -57% | 1858 | -39% | -63% | 18% of 2483 | +120% |
| yes | 1919 | 1916 | -10% | -1% | 1887 | -13% | -3% | 1715 | -16% | -4% | 9% of 1916 | +48324% |
