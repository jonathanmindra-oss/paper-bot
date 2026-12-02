# Coin tracker

Updated 2026-12-02 09:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2657 (each once, at first sight)
- Scam filter: 1852 pass, 805 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 321 | 318 | -21% | -27% | 296 | -42% | -56% | 180 | -52% | -68% | 32% of 320 | +62% |
| jup_trend | 1429 | 1420 | -6% | -0% | 1381 | -9% | -2% | 1079 | -8% | -0% | 6% of 1420 | +66010% |
| soltracker | 982 | 963 | -13% | -46% | 908 | -33% | -58% | 613 | -37% | -62% | 12% of 963 | +92% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2657 | 2626 | -10% | -3% | 2513 | -20% | -11% | 1833 | -21% | -13% | 11% of 2628 | +36315% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 805 | 799 | -3% | -0% | 766 | -17% | -2% | 607 | -18% | -3% | 14% of 799 | +119021% |
| pass | 1852 | 1827 | -13% | -6% | 1747 | -22% | -19% | 1226 | -23% | -24% | 10% of 1829 | +51% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1220 | 1197 | -17% | -48% | 1131 | -37% | -60% | 748 | -41% | -64% | 15% of 1198 | +87% |
| yes | 1437 | 1429 | -4% | -0% | 1382 | -7% | -1% | 1085 | -7% | -0% | 8% of 1430 | +65962% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1228 | 1206 | -14% | -43% | 1132 | -34% | -57% | 754 | -39% | -63% | 16% of 1208 | +87% |
| yes | 1429 | 1420 | -6% | -0% | 1381 | -9% | -2% | 1079 | -8% | -0% | 6% of 1420 | +66010% |
