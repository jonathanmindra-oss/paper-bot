# Coin tracker

Updated 2026-12-02 12:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2739 (each once, at first sight)
- Scam filter: 1904 pass, 835 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 337 | 326 | -21% | -25% | 310 | -43% | -56% | 195 | -52% | -68% | 32% of 328 | +62% |
| jup_trend | 1446 | 1438 | -7% | -0% | 1405 | -10% | -2% | 1099 | -9% | -0% | 7% of 1438 | +64883% |
| soltracker | 1036 | 1011 | -14% | -47% | 936 | -33% | -58% | 644 | -38% | -62% | 12% of 1011 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2739 | 2698 | -10% | -3% | 2577 | -20% | -11% | 1897 | -22% | -15% | 11% of 2700 | +35418% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 835 | 822 | -3% | -0% | 787 | -16% | -2% | 628 | -18% | -3% | 14% of 822 | +115852% |
| pass | 1904 | 1876 | -13% | -6% | 1790 | -22% | -19% | 1269 | -24% | -27% | 10% of 1878 | +54% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1283 | 1253 | -17% | -48% | 1165 | -36% | -60% | 792 | -42% | -65% | 15% of 1254 | +95% |
| yes | 1456 | 1445 | -4% | -0% | 1412 | -8% | -1% | 1105 | -7% | -0% | 8% of 1446 | +64562% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1293 | 1260 | -14% | -43% | 1172 | -33% | -57% | 798 | -40% | -63% | 16% of 1262 | +95% |
| yes | 1446 | 1438 | -7% | -0% | 1405 | -10% | -2% | 1099 | -9% | -0% | 7% of 1438 | +64883% |
