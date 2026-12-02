# Coin tracker

Updated 2026-12-02 13:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2770 (each once, at first sight)
- Scam filter: 1925 pass, 845 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 346 | 335 | -16% | -26% | 311 | -42% | -56% | 203 | -52% | -68% | 32% of 337 | +62% |
| jup_trend | 1453 | 1445 | -7% | -0% | 1412 | -10% | -2% | 1116 | -9% | -1% | 7% of 1445 | +64562% |
| soltracker | 1052 | 1021 | -14% | -46% | 941 | -33% | -58% | 657 | -38% | -63% | 12% of 1021 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2770 | 2722 | -10% | -3% | 2590 | -20% | -11% | 1929 | -22% | -15% | 11% of 2724 | +35241% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 845 | 833 | -3% | -0% | 789 | -16% | -2% | 633 | -18% | -3% | 14% of 833 | +115558% |
| pass | 1925 | 1889 | -12% | -6% | 1801 | -22% | -20% | 1296 | -24% | -27% | 10% of 1891 | +54% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1306 | 1267 | -16% | -48% | 1171 | -36% | -60% | 809 | -43% | -65% | 15% of 1268 | +95% |
| yes | 1464 | 1455 | -4% | -0% | 1419 | -7% | -1% | 1120 | -8% | -0% | 8% of 1456 | +64244% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1317 | 1277 | -13% | -43% | 1178 | -33% | -57% | 813 | -41% | -63% | 16% of 1279 | +95% |
| yes | 1453 | 1445 | -7% | -0% | 1412 | -10% | -2% | 1116 | -9% | -1% | 7% of 1445 | +64562% |
