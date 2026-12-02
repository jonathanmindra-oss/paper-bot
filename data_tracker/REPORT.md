# Coin tracker

Updated 2026-12-02 13:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2785 (each once, at first sight)
- Scam filter: 1935 pass, 850 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 350 | 339 | -16% | -26% | 314 | -42% | -56% | 203 | -52% | -68% | 32% of 341 | +62% |
| jup_trend | 1454 | 1447 | -7% | -0% | 1415 | -10% | -2% | 1132 | -9% | -1% | 7% of 1447 | +64425% |
| soltracker | 1063 | 1036 | -14% | -47% | 951 | -5% | -58% | 664 | -39% | -62% | 12% of 1036 | +137% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2785 | 2742 | -10% | -3% | 2606 | -10% | -12% | 1952 | -22% | -15% | 11% of 2744 | +35037% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 850 | 837 | -3% | -0% | 794 | -16% | -3% | 637 | -18% | -4% | 14% of 837 | +114831% |
| pass | 1935 | 1905 | -12% | -6% | 1812 | -8% | -20% | 1315 | -24% | -27% | 10% of 1907 | +72% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1319 | 1283 | -16% | -48% | 1182 | -14% | -60% | 816 | -43% | -64% | 14% of 1284 | +123% |
| yes | 1466 | 1459 | -5% | -0% | 1424 | -8% | -1% | 1136 | -8% | -1% | 9% of 1460 | +64018% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1331 | 1295 | -13% | -43% | 1191 | -11% | -57% | 820 | -41% | -63% | 16% of 1297 | +122% |
| yes | 1454 | 1447 | -7% | -0% | 1415 | -10% | -2% | 1132 | -9% | -1% | 7% of 1447 | +64425% |
