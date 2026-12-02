# Coin tracker

Updated 2026-12-02 10:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2671 (each once, at first sight)
- Scam filter: 1862 pass, 809 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 325 | 319 | -21% | -26% | 301 | -43% | -56% | 181 | -52% | -68% | 32% of 321 | +62% |
| jup_trend | 1434 | 1427 | -6% | -0% | 1392 | -10% | -2% | 1083 | -9% | -0% | 6% of 1427 | +65489% |
| soltracker | 988 | 982 | -14% | -46% | 915 | -33% | -58% | 622 | -37% | -62% | 12% of 982 | +100% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2671 | 2653 | -10% | -3% | 2536 | -21% | -11% | 1846 | -21% | -13% | 11% of 2655 | +35989% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 809 | 804 | -2% | -0% | 775 | -17% | -2% | 609 | -18% | -3% | 14% of 804 | +117641% |
| pass | 1862 | 1849 | -13% | -6% | 1761 | -22% | -19% | 1237 | -23% | -25% | 10% of 1851 | +54% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1229 | 1218 | -17% | -48% | 1140 | -37% | -60% | 758 | -41% | -64% | 15% of 1219 | +94% |
| yes | 1442 | 1435 | -4% | -0% | 1396 | -7% | -1% | 1088 | -7% | -0% | 8% of 1436 | +65301% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1237 | 1226 | -14% | -43% | 1144 | -34% | -57% | 763 | -39% | -63% | 16% of 1228 | +93% |
| yes | 1434 | 1427 | -6% | -0% | 1392 | -10% | -2% | 1083 | -9% | -0% | 6% of 1427 | +65489% |
