# Coin tracker

Updated 2026-12-02 08:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2626 (each once, at first sight)
- Scam filter: 1828 pass, 798 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 318 | 314 | -21% | -28% | 288 | -43% | -56% | 168 | -50% | -67% | 30% of 316 | +59% |
| jup_trend | 1420 | 1415 | -7% | -0% | 1359 | -10% | -2% | 1068 | -9% | -0% | 6% of 1415 | +67078% |
| soltracker | 963 | 951 | -13% | -46% | 892 | -33% | -59% | 601 | -36% | -62% | 12% of 951 | +86% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2626 | 2606 | -10% | -3% | 2467 | -21% | -11% | 1800 | -21% | -12% | 11% of 2608 | +36988% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 798 | 794 | -2% | -0% | 753 | -17% | -2% | 594 | -17% | -2% | 13% of 794 | +121074% |
| pass | 1828 | 1812 | -13% | -6% | 1714 | -22% | -19% | 1206 | -23% | -24% | 10% of 1814 | +47% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1197 | 1182 | -17% | -48% | 1109 | -37% | -60% | 732 | -41% | -64% | 15% of 1183 | +81% |
| yes | 1429 | 1424 | -4% | -0% | 1358 | -7% | -1% | 1068 | -7% | -0% | 7% of 1425 | +67127% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1206 | 1191 | -14% | -43% | 1108 | -34% | -58% | 732 | -38% | -63% | 16% of 1193 | +81% |
| yes | 1420 | 1415 | -7% | -0% | 1359 | -10% | -2% | 1068 | -9% | -0% | 6% of 1415 | +67078% |
