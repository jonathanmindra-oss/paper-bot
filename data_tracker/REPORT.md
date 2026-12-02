# Coin tracker

Updated 2026-12-02 10:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2664 (each once, at first sight)
- Scam filter: 1859 pass, 805 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 323 | 318 | -21% | -27% | 296 | -42% | -56% | 180 | -52% | -68% | 32% of 320 | +62% |
| jup_trend | 1429 | 1421 | -6% | -0% | 1382 | -9% | -2% | 1080 | -8% | -0% | 6% of 1421 | +65962% |
| soltracker | 988 | 972 | -13% | -46% | 915 | -33% | -58% | 613 | -37% | -62% | 12% of 972 | +100% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2664 | 2636 | -10% | -3% | 2521 | -20% | -11% | 1834 | -21% | -13% | 11% of 2638 | +36203% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 805 | 801 | -2% | -0% | 768 | -17% | -2% | 607 | -18% | -3% | 14% of 801 | +118713% |
| pass | 1859 | 1835 | -13% | -6% | 1753 | -22% | -19% | 1227 | -23% | -24% | 10% of 1837 | +54% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1227 | 1206 | -17% | -48% | 1138 | -37% | -60% | 748 | -41% | -64% | 15% of 1207 | +94% |
| yes | 1437 | 1430 | -4% | -0% | 1383 | -7% | -1% | 1086 | -7% | -0% | 8% of 1431 | +65915% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1235 | 1215 | -14% | -43% | 1139 | -34% | -57% | 754 | -39% | -63% | 16% of 1217 | +93% |
| yes | 1429 | 1421 | -6% | -0% | 1382 | -9% | -2% | 1080 | -8% | -0% | 6% of 1421 | +65962% |
