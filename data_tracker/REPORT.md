# Coin tracker

Updated 2026-12-02 14:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2813 (each once, at first sight)
- Scam filter: 1957 pass, 856 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 355 | 347 | -16% | -27% | 318 | -42% | -56% | 210 | -52% | -68% | 32% of 350 | +62% |
| jup_trend | 1464 | 1454 | -7% | -0% | 1420 | -10% | -2% | 1157 | -9% | -1% | 7% of 1454 | +64199% |
| soltracker | 1079 | 1063 | -14% | -47% | 963 | -5% | -58% | 684 | -38% | -62% | 12% of 1063 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2813 | 2782 | -10% | -3% | 2626 | -11% | -12% | 1999 | -22% | -16% | 11% of 2785 | +34771% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 856 | 850 | -4% | -0% | 799 | -16% | -3% | 644 | -18% | -4% | 14% of 850 | +114113% |
| pass | 1957 | 1932 | -12% | -6% | 1827 | -8% | -20% | 1355 | -25% | -27% | 10% of 1935 | +72% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1339 | 1318 | -15% | -48% | 1197 | -14% | -60% | 840 | -42% | -64% | 14% of 1319 | +122% |
| yes | 1474 | 1464 | -5% | -0% | 1429 | -8% | -1% | 1159 | -8% | -1% | 9% of 1466 | +63795% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1349 | 1328 | -13% | -43% | 1206 | -11% | -57% | 842 | -40% | -62% | 16% of 1331 | +121% |
| yes | 1464 | 1454 | -7% | -0% | 1420 | -10% | -2% | 1157 | -9% | -1% | 7% of 1454 | +64199% |
