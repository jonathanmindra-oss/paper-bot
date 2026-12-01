# Coin tracker

Updated 2026-12-01 23:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2365 (each once, at first sight)
- Scam filter: 1636 pass, 729 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 276 | 270 | -20% | -25% | 229 | -45% | -51% | 129 | -50% | -68% | 28% of 272 | +55% |
| jup_trend | 1321 | 1283 | -7% | -0% | 1200 | -11% | -1% | 929 | -7% | -0% | 6% of 1283 | +75955% |
| soltracker | 833 | 820 | -20% | -46% | 740 | -37% | -59% | 466 | -37% | -61% | 12% of 820 | +67% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2365 | 2308 | -12% | -2% | 2110 | -22% | -8% | 1489 | -19% | -9% | 10% of 2310 | +43225% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 729 | 721 | -5% | -0% | 675 | -16% | -2% | 501 | -14% | -1% | 12% of 721 | +135045% |
| pass | 1636 | 1587 | -16% | -6% | 1435 | -25% | -14% | 988 | -22% | -18% | 9% of 1589 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1043 | 1023 | -22% | -47% | 909 | -39% | -60% | 556 | -41% | -63% | 14% of 1024 | +67% |
| yes | 1322 | 1285 | -5% | -0% | 1201 | -9% | -1% | 933 | -6% | -0% | 7% of 1286 | +75890% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1044 | 1025 | -19% | -43% | 910 | -37% | -58% | 560 | -39% | -61% | 15% of 1027 | +65% |
| yes | 1321 | 1283 | -7% | -0% | 1200 | -11% | -1% | 929 | -7% | -0% | 6% of 1283 | +75955% |
