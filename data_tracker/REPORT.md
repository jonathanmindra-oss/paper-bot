# Coin tracker

Updated 2026-12-02 10:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2685 (each once, at first sight)
- Scam filter: 1867 pass, 818 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 325 | 319 | -21% | -26% | 301 | -43% | -56% | 182 | -52% | -68% | 32% of 321 | +62% |
| jup_trend | 1434 | 1428 | -6% | -0% | 1393 | -10% | -2% | 1084 | -9% | -0% | 6% of 1428 | +65442% |
| soltracker | 1002 | 982 | -14% | -46% | 918 | -32% | -58% | 622 | -37% | -62% | 12% of 982 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2685 | 2654 | -10% | -3% | 2540 | -20% | -11% | 1848 | -21% | -13% | 11% of 2656 | +35933% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 818 | 805 | -2% | -0% | 777 | -16% | -2% | 609 | -18% | -3% | 14% of 805 | +117341% |
| pass | 1867 | 1849 | -13% | -6% | 1763 | -22% | -19% | 1239 | -23% | -25% | 10% of 1851 | +54% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1243 | 1218 | -17% | -48% | 1143 | -36% | -60% | 759 | -41% | -64% | 15% of 1219 | +95% |
| yes | 1442 | 1436 | -4% | -0% | 1397 | -7% | -1% | 1089 | -7% | -0% | 8% of 1437 | +65254% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1251 | 1226 | -14% | -43% | 1147 | -33% | -57% | 764 | -39% | -63% | 16% of 1228 | +95% |
| yes | 1434 | 1428 | -6% | -0% | 1393 | -10% | -2% | 1084 | -9% | -0% | 6% of 1428 | +65442% |
