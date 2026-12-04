# Coin tracker

Updated 2026-12-04 04:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4282 (each once, at first sight)
- Scam filter: 3056 pass, 1226 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 662 | 654 | -5% | -15% | 624 | -37% | -49% | 469 | -51% | -70% | 34% of 658 | +80% |
| jup_trend | 1892 | 1882 | -9% | -0% | 1829 | -12% | -2% | 1616 | -16% | -4% | 9% of 1882 | +49855% |
| soltracker | 1848 | 1820 | -10% | -51% | 1724 | -21% | -59% | 1366 | -36% | -63% | 12% of 1821 | +127% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4282 | 4237 | -9% | -7% | 4061 | -18% | -30% | 3346 | -28% | -43% | 14% of 4242 | +22517% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1226 | 1219 | -3% | -1% | 1180 | -25% | -9% | 991 | -26% | -15% | 16% of 1219 | +77298% |
| pass | 3056 | 3018 | -12% | -11% | 2881 | -16% | -36% | 2355 | -28% | -48% | 13% of 3023 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2318 | 2284 | -12% | -50% | 2167 | -25% | -60% | 1714 | -40% | -65% | 15% of 2286 | +117% |
| yes | 1964 | 1953 | -7% | -0% | 1894 | -11% | -2% | 1632 | -15% | -3% | 13% of 1956 | +48145% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2376 | 2341 | -9% | -45% | 2218 | -23% | -57% | 1730 | -38% | -63% | 18% of 2346 | +115% |
| yes | 1892 | 1882 | -9% | -0% | 1829 | -12% | -2% | 1616 | -16% | -4% | 9% of 1882 | +49855% |
