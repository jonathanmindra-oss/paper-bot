# Coin tracker

Updated 2026-12-04 05:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4324 (each once, at first sight)
- Scam filter: 3091 pass, 1233 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 676 | 659 | -5% | -14% | 629 | -36% | -49% | 480 | -51% | -70% | 35% of 663 | +80% |
| jup_trend | 1901 | 1894 | -9% | -0% | 1846 | -13% | -2% | 1628 | -16% | -4% | 9% of 1894 | +49396% |
| soltracker | 1867 | 1847 | -11% | -51% | 1752 | -21% | -59% | 1383 | -37% | -63% | 12% of 1848 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4324 | 4280 | -10% | -7% | 4110 | -18% | -30% | 3385 | -28% | -44% | 14% of 4285 | +22251% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1233 | 1226 | -3% | -1% | 1191 | -25% | -9% | 1006 | -26% | -16% | 16% of 1226 | +76584% |
| pass | 3091 | 3054 | -12% | -12% | 2919 | -16% | -37% | 2379 | -28% | -49% | 13% of 3059 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2343 | 2318 | -12% | -50% | 2202 | -25% | -60% | 1737 | -40% | -65% | 15% of 2320 | +119% |
| yes | 1981 | 1962 | -7% | -0% | 1908 | -11% | -2% | 1648 | -15% | -4% | 13% of 1965 | +47793% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2409 | 2372 | -10% | -45% | 2250 | -23% | -57% | 1757 | -39% | -63% | 18% of 2377 | +117% |
| yes | 1901 | 1894 | -9% | -0% | 1846 | -13% | -2% | 1628 | -16% | -4% | 9% of 1894 | +49396% |
