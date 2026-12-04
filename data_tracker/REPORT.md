# Coin tracker

Updated 2026-12-04 06:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4362 (each once, at first sight)
- Scam filter: 3123 pass, 1239 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 682 | 673 | -5% | -13% | 637 | -36% | -47% | 488 | -51% | -70% | 35% of 677 | +79% |
| jup_trend | 1908 | 1904 | -9% | -0% | 1857 | -13% | -2% | 1683 | -16% | -4% | 9% of 1904 | +49104% |
| soltracker | 1892 | 1873 | -11% | -51% | 1777 | -21% | -60% | 1406 | -37% | -63% | 13% of 1874 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4362 | 4330 | -10% | -7% | 4154 | -19% | -31% | 3468 | -28% | -43% | 14% of 4335 | +22016% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1239 | 1234 | -3% | -1% | 1203 | -25% | -9% | 1026 | -26% | -16% | 16% of 1234 | +75822% |
| pass | 3123 | 3096 | -12% | -12% | 2951 | -16% | -37% | 2442 | -28% | -48% | 14% of 3101 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2375 | 2349 | -12% | -50% | 2231 | -25% | -60% | 1765 | -40% | -65% | 15% of 2351 | +119% |
| yes | 1987 | 1981 | -7% | -0% | 1923 | -11% | -2% | 1703 | -15% | -4% | 13% of 1984 | +47420% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2440 | 2412 | -10% | -44% | 2283 | -23% | -57% | 1785 | -39% | -63% | 18% of 2417 | +117% |
| yes | 1908 | 1904 | -9% | -0% | 1857 | -13% | -2% | 1683 | -16% | -4% | 9% of 1904 | +49104% |
