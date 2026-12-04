# Coin tracker

Updated 2026-12-04 22:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4887 (each once, at first sight)
- Scam filter: 3525 pass, 1362 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 815 | 809 | -6% | -9% | 779 | -33% | -36% | 624 | -46% | -64% | 34% of 813 | +71% |
| jup_trend | 2013 | 1996 | -10% | -1% | 1953 | -14% | -3% | 1829 | -16% | -5% | 10% of 1996 | +46692% |
| soltracker | 2188 | 2165 | -12% | -50% | 2049 | -21% | -59% | 1724 | -39% | -64% | 13% of 2168 | +128% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4887 | 4841 | -11% | -8% | 4655 | -19% | -33% | 4061 | -29% | -47% | 15% of 4848 | +19655% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1362 | 1354 | -5% | -2% | 1316 | -26% | -12% | 1180 | -28% | -22% | 17% of 1355 | +69319% |
| pass | 3525 | 3487 | -13% | -13% | 3339 | -16% | -38% | 2881 | -29% | -51% | 14% of 3493 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2765 | 2736 | -13% | -48% | 2595 | -24% | -59% | 2167 | -41% | -64% | 15% of 2740 | +115% |
| yes | 2122 | 2105 | -7% | -0% | 2060 | -12% | -2% | 1894 | -15% | -4% | 14% of 2108 | +44268% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2860 | 2831 | -11% | -40% | 2688 | -22% | -56% | 2218 | -39% | -63% | 18% of 2838 | +113% |
| yes | 2013 | 1996 | -10% | -1% | 1953 | -14% | -3% | 1829 | -16% | -5% | 10% of 1996 | +46692% |
