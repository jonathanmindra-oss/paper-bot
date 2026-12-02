# Coin tracker

Updated 2026-12-02 10:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2669 (each once, at first sight)
- Scam filter: 1861 pass, 808 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 324 | 318 | -21% | -27% | 301 | -43% | -56% | 181 | -52% | -68% | 32% of 320 | +62% |
| jup_trend | 1433 | 1427 | -6% | -0% | 1392 | -10% | -2% | 1083 | -9% | -0% | 6% of 1427 | +65489% |
| soltracker | 988 | 972 | -13% | -46% | 915 | -33% | -58% | 622 | -37% | -62% | 12% of 972 | +100% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2669 | 2642 | -10% | -3% | 2536 | -21% | -11% | 1846 | -21% | -13% | 11% of 2644 | +35989% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 808 | 803 | -2% | -0% | 775 | -17% | -2% | 609 | -18% | -3% | 14% of 803 | +117641% |
| pass | 1861 | 1839 | -13% | -6% | 1761 | -22% | -19% | 1237 | -23% | -25% | 10% of 1841 | +54% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1229 | 1207 | -17% | -48% | 1140 | -37% | -60% | 758 | -41% | -64% | 15% of 1208 | +94% |
| yes | 1440 | 1435 | -4% | -0% | 1396 | -7% | -1% | 1088 | -7% | -0% | 8% of 1436 | +65301% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1236 | 1215 | -14% | -43% | 1144 | -34% | -57% | 763 | -39% | -63% | 17% of 1217 | +93% |
| yes | 1433 | 1427 | -6% | -0% | 1392 | -10% | -2% | 1083 | -9% | -0% | 6% of 1427 | +65489% |
