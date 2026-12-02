# Coin tracker

Updated 2026-12-02 09:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2656 (each once, at first sight)
- Scam filter: 1851 pass, 805 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 321 | 316 | -21% | -27% | 296 | -42% | -56% | 180 | -52% | -68% | 31% of 318 | +62% |
| jup_trend | 1428 | 1420 | -6% | -0% | 1381 | -9% | -2% | 1079 | -8% | -0% | 6% of 1420 | +66010% |
| soltracker | 982 | 963 | -13% | -46% | 908 | -33% | -58% | 613 | -37% | -62% | 12% of 963 | +92% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2656 | 2624 | -10% | -3% | 2513 | -20% | -11% | 1833 | -21% | -13% | 11% of 2626 | +36315% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 805 | 798 | -2% | -0% | 766 | -17% | -2% | 607 | -18% | -3% | 13% of 798 | +119021% |
| pass | 1851 | 1826 | -13% | -6% | 1747 | -22% | -19% | 1226 | -23% | -24% | 10% of 1828 | +51% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1219 | 1196 | -17% | -48% | 1131 | -37% | -60% | 748 | -41% | -64% | 15% of 1197 | +87% |
| yes | 1437 | 1428 | -4% | -0% | 1382 | -7% | -1% | 1085 | -7% | -0% | 8% of 1429 | +65962% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1228 | 1204 | -14% | -43% | 1132 | -34% | -57% | 754 | -39% | -63% | 16% of 1206 | +87% |
| yes | 1428 | 1420 | -6% | -0% | 1381 | -9% | -2% | 1079 | -8% | -0% | 6% of 1420 | +66010% |
