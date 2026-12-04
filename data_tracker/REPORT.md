# Coin tracker

Updated 2026-12-04 03:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4242 (each once, at first sight)
- Scam filter: 3023 pass, 1219 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 658 | 649 | -5% | -15% | 613 | -38% | -51% | 459 | -51% | -70% | 34% of 653 | +81% |
| jup_trend | 1882 | 1871 | -9% | -0% | 1822 | -12% | -2% | 1607 | -16% | -4% | 9% of 1871 | +50046% |
| soltracker | 1821 | 1805 | -10% | -51% | 1691 | -21% | -59% | 1343 | -36% | -63% | 12% of 1806 | +128% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4242 | 4207 | -9% | -7% | 4011 | -18% | -30% | 3304 | -27% | -43% | 14% of 4212 | +22796% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1219 | 1212 | -3% | -1% | 1170 | -25% | -9% | 979 | -26% | -15% | 16% of 1212 | +77958% |
| pass | 3023 | 2995 | -12% | -11% | 2841 | -16% | -36% | 2325 | -28% | -48% | 13% of 3000 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2286 | 2265 | -12% | -50% | 2128 | -25% | -60% | 1684 | -39% | -65% | 15% of 2267 | +117% |
| yes | 1956 | 1942 | -6% | -0% | 1883 | -11% | -2% | 1620 | -15% | -3% | 13% of 1945 | +48426% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2346 | 2322 | -10% | -45% | 2175 | -23% | -57% | 1697 | -38% | -63% | 18% of 2327 | +115% |
| yes | 1882 | 1871 | -9% | -0% | 1822 | -12% | -2% | 1607 | -16% | -4% | 9% of 1871 | +50046% |
