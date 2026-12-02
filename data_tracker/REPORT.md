# Coin tracker

Updated 2026-12-02 10:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2664 (each once, at first sight)
- Scam filter: 1859 pass, 805 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 323 | 318 | -21% | -27% | 299 | -43% | -56% | 180 | -52% | -68% | 32% of 320 | +62% |
| jup_trend | 1429 | 1423 | -6% | -0% | 1385 | -9% | -2% | 1082 | -9% | -0% | 6% of 1423 | +65820% |
| soltracker | 988 | 972 | -13% | -46% | 915 | -33% | -58% | 613 | -37% | -62% | 12% of 972 | +100% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2664 | 2638 | -10% | -3% | 2527 | -20% | -11% | 1836 | -21% | -13% | 11% of 2640 | +36117% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 805 | 802 | -2% | -0% | 770 | -17% | -3% | 607 | -18% | -3% | 14% of 802 | +118404% |
| pass | 1859 | 1836 | -13% | -6% | 1757 | -22% | -19% | 1229 | -23% | -24% | 10% of 1838 | +54% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1227 | 1206 | -17% | -48% | 1140 | -37% | -60% | 749 | -41% | -64% | 15% of 1207 | +94% |
| yes | 1437 | 1432 | -4% | -0% | 1387 | -7% | -1% | 1087 | -7% | -0% | 8% of 1433 | +65725% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1235 | 1215 | -14% | -43% | 1142 | -34% | -57% | 754 | -39% | -63% | 16% of 1217 | +93% |
| yes | 1429 | 1423 | -6% | -0% | 1385 | -9% | -2% | 1082 | -9% | -0% | 6% of 1423 | +65820% |
