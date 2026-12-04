# Coin tracker

Updated 2026-12-04 03:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4245 (each once, at first sight)
- Scam filter: 3025 pass, 1220 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 659 | 651 | -5% | -15% | 614 | -38% | -50% | 459 | -51% | -70% | 34% of 655 | +81% |
| jup_trend | 1884 | 1875 | -9% | -0% | 1822 | -12% | -2% | 1607 | -16% | -4% | 9% of 1875 | +50046% |
| soltracker | 1821 | 1805 | -10% | -51% | 1691 | -21% | -59% | 1343 | -36% | -63% | 12% of 1806 | +128% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4245 | 4213 | -9% | -7% | 4012 | -18% | -30% | 3304 | -27% | -43% | 14% of 4218 | +22791% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1220 | 1213 | -3% | -1% | 1170 | -25% | -9% | 979 | -26% | -15% | 16% of 1213 | +77958% |
| pass | 3025 | 3000 | -12% | -11% | 2842 | -16% | -36% | 2325 | -28% | -48% | 13% of 3005 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2287 | 2268 | -12% | -50% | 2128 | -25% | -60% | 1684 | -39% | -65% | 15% of 2270 | +117% |
| yes | 1958 | 1945 | -7% | -0% | 1884 | -11% | -2% | 1620 | -15% | -3% | 13% of 1948 | +48401% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2347 | 2324 | -10% | -45% | 2176 | -23% | -57% | 1697 | -38% | -63% | 18% of 2329 | +115% |
| yes | 1884 | 1875 | -9% | -0% | 1822 | -12% | -2% | 1607 | -16% | -4% | 9% of 1875 | +50046% |
