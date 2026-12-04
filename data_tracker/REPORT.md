# Coin tracker

Updated 2026-12-04 04:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4285 (each once, at first sight)
- Scam filter: 3059 pass, 1226 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 663 | 656 | -5% | -14% | 624 | -37% | -49% | 470 | -51% | -70% | 34% of 660 | +80% |
| jup_trend | 1894 | 1886 | -9% | -0% | 1834 | -13% | -2% | 1616 | -16% | -4% | 9% of 1886 | +49719% |
| soltracker | 1848 | 1820 | -10% | -51% | 1724 | -21% | -59% | 1366 | -36% | -63% | 13% of 1821 | +127% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4285 | 4243 | -9% | -7% | 4066 | -18% | -30% | 3347 | -28% | -43% | 14% of 4248 | +22489% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1226 | 1220 | -3% | -1% | 1180 | -25% | -9% | 991 | -26% | -15% | 16% of 1220 | +77298% |
| pass | 3059 | 3023 | -12% | -11% | 2886 | -16% | -37% | 2356 | -28% | -48% | 13% of 3028 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2320 | 2287 | -12% | -50% | 2170 | -25% | -60% | 1714 | -40% | -65% | 15% of 2289 | +116% |
| yes | 1965 | 1956 | -6% | -0% | 1896 | -11% | -2% | 1633 | -15% | -3% | 13% of 1959 | +48095% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2377 | 2343 | -9% | -45% | 2218 | -23% | -57% | 1731 | -38% | -63% | 18% of 2348 | +115% |
| yes | 1894 | 1886 | -9% | -0% | 1834 | -13% | -2% | 1616 | -16% | -4% | 9% of 1886 | +49719% |
