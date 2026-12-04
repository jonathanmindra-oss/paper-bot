# Coin tracker

Updated 2026-12-04 09:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4430 (each once, at first sight)
- Scam filter: 3176 pass, 1254 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 707 | 694 | -5% | -11% | 656 | -35% | -45% | 513 | -50% | -70% | 34% of 698 | +77% |
| jup_trend | 1918 | 1915 | -10% | -1% | 1886 | -13% | -2% | 1712 | -16% | -4% | 9% of 1915 | +48349% |
| soltracker | 1925 | 1916 | -11% | -51% | 1836 | -18% | -60% | 1448 | -37% | -63% | 13% of 1917 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4430 | 4405 | -10% | -7% | 4259 | -17% | -31% | 3563 | -28% | -43% | 14% of 4410 | +21477% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1254 | 1250 | -3% | -1% | 1222 | -25% | -9% | 1061 | -27% | -17% | 16% of 1250 | +74643% |
| pass | 3176 | 3155 | -12% | -12% | 3037 | -14% | -37% | 2502 | -28% | -48% | 14% of 3160 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2422 | 2409 | -12% | -49% | 2303 | -23% | -60% | 1821 | -40% | -65% | 15% of 2411 | +122% |
| yes | 2008 | 1996 | -7% | -0% | 1956 | -11% | -2% | 1742 | -15% | -4% | 13% of 1999 | +46620% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2498 | 2476 | -10% | -44% | 2359 | -21% | -57% | 1851 | -39% | -63% | 18% of 2481 | +120% |
| yes | 1918 | 1915 | -10% | -1% | 1886 | -13% | -2% | 1712 | -16% | -4% | 9% of 1915 | +48349% |
