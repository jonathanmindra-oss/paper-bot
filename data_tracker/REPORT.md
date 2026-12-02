# Coin tracker

Updated 2026-12-02 08:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2626 (each once, at first sight)
- Scam filter: 1828 pass, 798 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 318 | 312 | -21% | -29% | 288 | -43% | -56% | 168 | -50% | -67% | 30% of 314 | +59% |
| jup_trend | 1420 | 1415 | -7% | -0% | 1357 | -10% | -2% | 1068 | -9% | -0% | 6% of 1415 | +67177% |
| soltracker | 963 | 951 | -13% | -46% | 892 | -33% | -59% | 596 | -36% | -62% | 12% of 951 | +86% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2626 | 2604 | -10% | -3% | 2465 | -20% | -11% | 1795 | -21% | -12% | 11% of 2606 | +37018% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 798 | 793 | -2% | -0% | 753 | -17% | -2% | 593 | -17% | -2% | 13% of 793 | +121074% |
| pass | 1828 | 1811 | -13% | -6% | 1712 | -22% | -19% | 1202 | -22% | -24% | 10% of 1813 | +47% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1197 | 1182 | -17% | -48% | 1109 | -37% | -60% | 727 | -40% | -64% | 15% of 1183 | +81% |
| yes | 1429 | 1422 | -4% | -0% | 1356 | -7% | -1% | 1068 | -7% | -0% | 7% of 1423 | +67226% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1206 | 1189 | -14% | -43% | 1108 | -34% | -58% | 727 | -38% | -63% | 16% of 1191 | +81% |
| yes | 1420 | 1415 | -7% | -0% | 1357 | -10% | -2% | 1068 | -9% | -0% | 6% of 1415 | +67177% |
