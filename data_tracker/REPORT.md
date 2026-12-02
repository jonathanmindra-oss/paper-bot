# Coin tracker

Updated 2026-12-02 09:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2656 (each once, at first sight)
- Scam filter: 1851 pass, 805 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 321 | 316 | -21% | -27% | 294 | -43% | -56% | 177 | -52% | -68% | 31% of 318 | +61% |
| jup_trend | 1428 | 1419 | -6% | -0% | 1376 | -9% | -2% | 1079 | -8% | -0% | 6% of 1419 | +66250% |
| soltracker | 982 | 963 | -13% | -46% | 908 | -33% | -58% | 602 | -36% | -62% | 12% of 963 | +92% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2656 | 2623 | -10% | -3% | 2506 | -20% | -11% | 1821 | -21% | -12% | 11% of 2625 | +36416% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 805 | 798 | -2% | -0% | 764 | -17% | -2% | 603 | -17% | -2% | 13% of 798 | +119333% |
| pass | 1851 | 1825 | -13% | -6% | 1742 | -22% | -19% | 1218 | -23% | -24% | 10% of 1827 | +51% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1219 | 1195 | -17% | -48% | 1129 | -37% | -60% | 736 | -41% | -64% | 15% of 1196 | +87% |
| yes | 1437 | 1428 | -4% | -0% | 1377 | -7% | -1% | 1085 | -7% | -0% | 8% of 1429 | +66202% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1228 | 1204 | -14% | -43% | 1130 | -34% | -57% | 742 | -39% | -63% | 16% of 1206 | +87% |
| yes | 1428 | 1419 | -6% | -0% | 1376 | -9% | -2% | 1079 | -8% | -0% | 6% of 1419 | +66250% |
