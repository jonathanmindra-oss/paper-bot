# Coin tracker

Updated 2026-12-02 11:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2701 (each once, at first sight)
- Scam filter: 1878 pass, 823 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 329 | 322 | -21% | -25% | 309 | -43% | -56% | 189 | -52% | -68% | 32% of 324 | +62% |
| jup_trend | 1438 | 1433 | -6% | -0% | 1397 | -10% | -2% | 1089 | -9% | -0% | 6% of 1433 | +65254% |
| soltracker | 1011 | 988 | -14% | -46% | 922 | -32% | -58% | 633 | -38% | -63% | 12% of 988 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2701 | 2667 | -10% | -3% | 2555 | -20% | -11% | 1870 | -22% | -14% | 11% of 2669 | +35722% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 823 | 808 | -2% | -0% | 781 | -16% | -2% | 616 | -18% | -3% | 14% of 808 | +116741% |
| pass | 1878 | 1859 | -13% | -6% | 1774 | -22% | -19% | 1254 | -24% | -26% | 10% of 1861 | +54% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1254 | 1228 | -17% | -48% | 1150 | -36% | -60% | 774 | -42% | -64% | 15% of 1229 | +95% |
| yes | 1447 | 1439 | -4% | -0% | 1405 | -8% | -1% | 1096 | -8% | -0% | 8% of 1440 | +64883% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1263 | 1234 | -14% | -43% | 1158 | -33% | -57% | 781 | -40% | -63% | 16% of 1236 | +95% |
| yes | 1438 | 1433 | -6% | -0% | 1397 | -10% | -2% | 1089 | -9% | -0% | 6% of 1433 | +65254% |
