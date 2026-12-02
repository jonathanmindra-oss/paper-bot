# Coin tracker

Updated 2026-12-02 08:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2629 (each once, at first sight)
- Scam filter: 1830 pass, 799 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 320 | 314 | -21% | -28% | 289 | -43% | -56% | 169 | -50% | -67% | 30% of 316 | +59% |
| jup_trend | 1421 | 1416 | -6% | -0% | 1361 | -10% | -2% | 1074 | -8% | -0% | 6% of 1416 | +66980% |
| soltracker | 963 | 956 | -13% | -46% | 900 | -33% | -58% | 601 | -36% | -62% | 12% of 956 | +85% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2629 | 2612 | -10% | -3% | 2478 | -20% | -11% | 1807 | -21% | -12% | 11% of 2614 | +36824% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 799 | 796 | -2% | -0% | 756 | -16% | -2% | 596 | -17% | -2% | 13% of 796 | +120594% |
| pass | 1830 | 1816 | -13% | -6% | 1722 | -22% | -19% | 1211 | -22% | -24% | 10% of 1818 | +47% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1198 | 1187 | -17% | -48% | 1118 | -36% | -60% | 732 | -41% | -64% | 15% of 1188 | +81% |
| yes | 1431 | 1425 | -4% | -0% | 1360 | -7% | -1% | 1075 | -7% | -0% | 7% of 1426 | +67028% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1208 | 1196 | -14% | -43% | 1117 | -34% | -57% | 733 | -38% | -63% | 16% of 1198 | +81% |
| yes | 1421 | 1416 | -6% | -0% | 1361 | -10% | -2% | 1074 | -8% | -0% | 6% of 1416 | +66980% |
