# Coin tracker

Updated 2026-12-04 08:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4403 (each once, at first sight)
- Scam filter: 3153 pass, 1250 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 698 | 681 | -5% | -12% | 652 | -36% | -45% | 499 | -51% | -70% | 34% of 685 | +78% |
| jup_trend | 1915 | 1909 | -9% | -1% | 1876 | -13% | -2% | 1706 | -16% | -4% | 9% of 1909 | +48607% |
| soltracker | 1910 | 1900 | -11% | -51% | 1806 | -18% | -60% | 1430 | -37% | -63% | 13% of 1901 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4403 | 4370 | -10% | -7% | 4216 | -17% | -31% | 3525 | -28% | -43% | 14% of 4375 | +21695% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1250 | 1241 | -3% | -1% | 1213 | -25% | -9% | 1049 | -26% | -17% | 16% of 1241 | +75197% |
| pass | 3153 | 3129 | -12% | -12% | 3003 | -14% | -37% | 2476 | -28% | -48% | 14% of 3134 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2404 | 2384 | -12% | -49% | 2269 | -23% | -60% | 1793 | -40% | -65% | 15% of 2386 | +122% |
| yes | 1999 | 1986 | -7% | -0% | 1947 | -11% | -2% | 1732 | -15% | -4% | 13% of 1989 | +46836% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2474 | 2447 | -10% | -44% | 2326 | -21% | -57% | 1819 | -39% | -63% | 18% of 2452 | +120% |
| yes | 1915 | 1909 | -9% | -1% | 1876 | -13% | -2% | 1706 | -16% | -4% | 9% of 1909 | +48607% |
