# Coin tracker

Updated 2026-12-02 13:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2785 (each once, at first sight)
- Scam filter: 1935 pass, 850 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 350 | 341 | -16% | -26% | 314 | -42% | -56% | 203 | -52% | -68% | 32% of 343 | +62% |
| jup_trend | 1454 | 1449 | -7% | -0% | 1416 | -10% | -2% | 1134 | -9% | -1% | 7% of 1449 | +64380% |
| soltracker | 1063 | 1036 | -14% | -47% | 956 | -5% | -58% | 664 | -39% | -62% | 12% of 1036 | +136% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2785 | 2746 | -10% | -3% | 2612 | -10% | -12% | 1954 | -22% | -15% | 11% of 2748 | +34957% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 850 | 837 | -3% | -0% | 796 | -16% | -3% | 637 | -18% | -4% | 14% of 837 | +114543% |
| pass | 1935 | 1909 | -12% | -6% | 1816 | -8% | -20% | 1317 | -24% | -27% | 10% of 1911 | +73% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1319 | 1285 | -16% | -48% | 1187 | -14% | -60% | 816 | -43% | -64% | 14% of 1286 | +122% |
| yes | 1466 | 1461 | -4% | -0% | 1425 | -8% | -1% | 1138 | -8% | -1% | 9% of 1462 | +63974% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1331 | 1297 | -13% | -43% | 1196 | -11% | -57% | 820 | -41% | -63% | 16% of 1299 | +122% |
| yes | 1454 | 1449 | -7% | -0% | 1416 | -10% | -2% | 1134 | -9% | -1% | 7% of 1449 | +64380% |
