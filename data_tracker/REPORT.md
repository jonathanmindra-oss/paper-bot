# Coin tracker

Updated 2026-12-02 11:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2700 (each once, at first sight)
- Scam filter: 1878 pass, 822 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 328 | 321 | -21% | -25% | 308 | -43% | -56% | 189 | -52% | -68% | 32% of 323 | +62% |
| jup_trend | 1438 | 1429 | -6% | -0% | 1397 | -10% | -2% | 1087 | -9% | -0% | 6% of 1429 | +65254% |
| soltracker | 1011 | 988 | -14% | -46% | 922 | -32% | -58% | 627 | -37% | -62% | 12% of 988 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2700 | 2662 | -10% | -3% | 2554 | -20% | -11% | 1862 | -22% | -14% | 11% of 2664 | +35736% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 822 | 805 | -2% | -0% | 781 | -16% | -2% | 614 | -18% | -3% | 14% of 805 | +116741% |
| pass | 1878 | 1857 | -13% | -6% | 1773 | -22% | -19% | 1248 | -23% | -25% | 10% of 1859 | +54% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1254 | 1226 | -17% | -48% | 1149 | -36% | -60% | 768 | -42% | -64% | 15% of 1227 | +95% |
| yes | 1446 | 1436 | -4% | -0% | 1405 | -8% | -1% | 1094 | -7% | -0% | 8% of 1437 | +64883% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1262 | 1233 | -14% | -43% | 1157 | -33% | -57% | 775 | -40% | -63% | 16% of 1235 | +95% |
| yes | 1438 | 1429 | -6% | -0% | 1397 | -10% | -2% | 1087 | -9% | -0% | 6% of 1429 | +65254% |
