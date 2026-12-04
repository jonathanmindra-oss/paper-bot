# Coin tracker

Updated 2026-12-04 01:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4211 (each once, at first sight)
- Scam filter: 2999 pass, 1212 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 653 | 637 | -5% | -17% | 604 | -38% | -51% | 447 | -50% | -70% | 34% of 641 | +82% |
| jup_trend | 1870 | 1858 | -9% | -0% | 1809 | -12% | -2% | 1598 | -16% | -4% | 9% of 1858 | +50406% |
| soltracker | 1806 | 1785 | -11% | -51% | 1650 | -20% | -60% | 1328 | -36% | -63% | 12% of 1786 | +126% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4211 | 4163 | -10% | -7% | 3949 | -18% | -29% | 3271 | -27% | -42% | 14% of 4168 | +23152% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1212 | 1204 | -3% | -1% | 1156 | -24% | -8% | 976 | -25% | -15% | 16% of 1204 | +78902% |
| pass | 2999 | 2959 | -13% | -12% | 2793 | -15% | -36% | 2295 | -28% | -48% | 13% of 2964 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2267 | 2239 | -12% | -50% | 2080 | -25% | -60% | 1661 | -39% | -65% | 15% of 2241 | +116% |
| yes | 1944 | 1924 | -7% | -0% | 1869 | -11% | -2% | 1610 | -14% | -3% | 12% of 1927 | +48789% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2327 | 2291 | -10% | -45% | 2126 | -23% | -58% | 1673 | -38% | -63% | 18% of 2296 | +114% |
| yes | 1870 | 1858 | -9% | -0% | 1809 | -12% | -2% | 1598 | -16% | -4% | 9% of 1858 | +50406% |
