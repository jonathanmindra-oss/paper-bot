# Coin tracker

Updated 2026-12-04 02:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4220 (each once, at first sight)
- Scam filter: 3007 pass, 1213 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 656 | 642 | -5% | -17% | 606 | -38% | -51% | 452 | -50% | -70% | 34% of 646 | +82% |
| jup_trend | 1876 | 1862 | -9% | -0% | 1815 | -12% | -2% | 1599 | -16% | -4% | 9% of 1862 | +50239% |
| soltracker | 1806 | 1785 | -11% | -51% | 1666 | -21% | -60% | 1328 | -36% | -63% | 12% of 1786 | +129% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4220 | 4172 | -10% | -7% | 3972 | -18% | -29% | 3277 | -27% | -42% | 14% of 4177 | +23020% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1213 | 1205 | -3% | -1% | 1162 | -25% | -8% | 976 | -25% | -15% | 16% of 1205 | +78495% |
| pass | 3007 | 2967 | -12% | -12% | 2810 | -16% | -36% | 2301 | -28% | -48% | 13% of 2972 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2270 | 2242 | -12% | -50% | 2097 | -25% | -60% | 1665 | -39% | -65% | 15% of 2244 | +118% |
| yes | 1950 | 1930 | -6% | -0% | 1875 | -11% | -2% | 1612 | -14% | -3% | 12% of 1933 | +48633% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2330 | 2296 | -10% | -45% | 2143 | -23% | -58% | 1678 | -38% | -63% | 18% of 2301 | +117% |
| yes | 1876 | 1862 | -9% | -0% | 1815 | -12% | -2% | 1599 | -16% | -4% | 9% of 1862 | +50239% |
