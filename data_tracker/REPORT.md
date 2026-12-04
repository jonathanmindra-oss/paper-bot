# Coin tracker

Updated 2026-12-04 02:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4214 (each once, at first sight)
- Scam filter: 3002 pass, 1212 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 654 | 639 | -5% | -17% | 605 | -38% | -51% | 450 | -50% | -70% | 34% of 643 | +82% |
| jup_trend | 1872 | 1860 | -9% | -0% | 1813 | -12% | -2% | 1598 | -16% | -4% | 9% of 1860 | +50295% |
| soltracker | 1806 | 1785 | -11% | -51% | 1666 | -21% | -60% | 1328 | -36% | -63% | 12% of 1786 | +129% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4214 | 4167 | -10% | -7% | 3969 | -18% | -29% | 3274 | -27% | -42% | 14% of 4172 | +23037% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1212 | 1205 | -3% | -1% | 1160 | -25% | -8% | 976 | -25% | -15% | 16% of 1205 | +78630% |
| pass | 3002 | 2962 | -13% | -12% | 2809 | -16% | -36% | 2298 | -28% | -48% | 13% of 2967 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2269 | 2240 | -12% | -50% | 2096 | -25% | -60% | 1664 | -39% | -65% | 15% of 2242 | +118% |
| yes | 1945 | 1927 | -7% | -0% | 1873 | -11% | -2% | 1610 | -14% | -3% | 12% of 1930 | +48685% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2328 | 2293 | -10% | -45% | 2142 | -23% | -58% | 1676 | -38% | -63% | 18% of 2298 | +117% |
| yes | 1872 | 1860 | -9% | -0% | 1813 | -12% | -2% | 1598 | -16% | -4% | 9% of 1860 | +50295% |
