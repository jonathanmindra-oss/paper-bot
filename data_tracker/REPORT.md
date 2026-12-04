# Coin tracker

Updated 2026-12-04 08:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4400 (each once, at first sight)
- Scam filter: 3150 pass, 1250 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 696 | 680 | -5% | -12% | 649 | -36% | -45% | 499 | -51% | -70% | 35% of 684 | +78% |
| jup_trend | 1914 | 1909 | -9% | -1% | 1871 | -13% | -2% | 1703 | -16% | -4% | 9% of 1909 | +48737% |
| soltracker | 1910 | 1891 | -11% | -51% | 1806 | -18% | -60% | 1430 | -37% | -63% | 13% of 1892 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4400 | 4360 | -10% | -7% | 4208 | -17% | -31% | 3522 | -28% | -43% | 14% of 4365 | +21736% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1250 | 1240 | -3% | -1% | 1212 | -25% | -9% | 1049 | -26% | -17% | 16% of 1240 | +75259% |
| pass | 3150 | 3120 | -12% | -12% | 2996 | -14% | -37% | 2473 | -28% | -48% | 14% of 3125 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2402 | 2375 | -12% | -49% | 2266 | -23% | -60% | 1793 | -40% | -65% | 15% of 2377 | +122% |
| yes | 1998 | 1985 | -7% | -0% | 1942 | -11% | -2% | 1729 | -15% | -4% | 13% of 1988 | +46956% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2472 | 2437 | -10% | -44% | 2323 | -21% | -57% | 1819 | -39% | -63% | 18% of 2442 | +120% |
| yes | 1914 | 1909 | -9% | -1% | 1871 | -13% | -2% | 1703 | -16% | -4% | 9% of 1909 | +48737% |
