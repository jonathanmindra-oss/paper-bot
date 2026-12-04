# Coin tracker

Updated 2026-12-04 06:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4348 (each once, at first sight)
- Scam filter: 3111 pass, 1237 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 681 | 672 | -5% | -13% | 637 | -36% | -47% | 487 | -51% | -70% | 34% of 676 | +79% |
| jup_trend | 1908 | 1901 | -9% | -0% | 1856 | -13% | -2% | 1680 | -16% | -4% | 9% of 1901 | +49131% |
| soltracker | 1879 | 1866 | -11% | -51% | 1777 | -21% | -60% | 1406 | -37% | -63% | 13% of 1867 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4348 | 4319 | -10% | -7% | 4153 | -19% | -31% | 3464 | -28% | -43% | 14% of 4324 | +22021% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1237 | 1233 | -3% | -1% | 1202 | -25% | -9% | 1026 | -26% | -16% | 16% of 1233 | +75885% |
| pass | 3111 | 3086 | -12% | -12% | 2951 | -16% | -37% | 2438 | -28% | -48% | 14% of 3091 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2361 | 2341 | -12% | -50% | 2231 | -25% | -60% | 1764 | -40% | -65% | 15% of 2343 | +119% |
| yes | 1987 | 1978 | -7% | -0% | 1922 | -11% | -2% | 1700 | -15% | -4% | 13% of 1981 | +47445% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2426 | 2404 | -10% | -44% | 2283 | -23% | -57% | 1784 | -39% | -63% | 18% of 2409 | +117% |
| yes | 1908 | 1901 | -9% | -0% | 1856 | -13% | -2% | 1680 | -16% | -4% | 9% of 1901 | +49131% |
