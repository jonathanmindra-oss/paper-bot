# Coin tracker

Updated 2026-12-02 14:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2787 (each once, at first sight)
- Scam filter: 1937 pass, 850 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 350 | 341 | -16% | -26% | 314 | -42% | -56% | 204 | -52% | -68% | 32% of 343 | +62% |
| jup_trend | 1456 | 1450 | -7% | -0% | 1417 | -10% | -2% | 1135 | -9% | -1% | 7% of 1450 | +64335% |
| soltracker | 1063 | 1052 | -14% | -47% | 956 | -5% | -58% | 664 | -39% | -62% | 12% of 1052 | +136% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2787 | 2762 | -10% | -3% | 2613 | -10% | -12% | 1956 | -22% | -15% | 11% of 2764 | +34944% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 850 | 844 | -4% | -0% | 796 | -16% | -3% | 637 | -18% | -4% | 14% of 844 | +114543% |
| pass | 1937 | 1918 | -13% | -6% | 1817 | -8% | -20% | 1319 | -24% | -27% | 10% of 1920 | +73% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1320 | 1301 | -16% | -48% | 1187 | -14% | -60% | 817 | -43% | -64% | 14% of 1302 | +122% |
| yes | 1467 | 1461 | -4% | -0% | 1426 | -8% | -1% | 1139 | -8% | -0% | 9% of 1462 | +63929% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1331 | 1312 | -13% | -44% | 1196 | -11% | -57% | 821 | -41% | -63% | 16% of 1314 | +122% |
| yes | 1456 | 1450 | -7% | -0% | 1417 | -10% | -2% | 1135 | -9% | -1% | 7% of 1450 | +64335% |
