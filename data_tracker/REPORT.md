# Coin tracker

Updated 2026-12-01 19:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2156 (each once, at first sight)
- Scam filter: 1470 pass, 686 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 240 | 231 | -21% | -25% | 201 | -47% | -57% | 104 | -52% | -68% | 29% of 233 | +54% |
| jup_trend | 1221 | 1202 | -6% | -0% | 1110 | -9% | -1% | 826 | -5% | +0% | 5% of 1202 | +82112% |
| soltracker | 754 | 740 | -23% | -46% | 657 | -36% | -59% | 356 | -35% | -61% | 12% of 740 | +72% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2156 | 2114 | -13% | -2% | 1922 | -21% | -7% | 1267 | -16% | -6% | 9% of 2116 | +47451% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 686 | 676 | -5% | -0% | 632 | -15% | -1% | 441 | -12% | -1% | 12% of 676 | +144232% |
| pass | 1470 | 1438 | -16% | -5% | 1290 | -24% | -12% | 826 | -19% | -12% | 8% of 1440 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 935 | 912 | -24% | -47% | 808 | -39% | -61% | 423 | -38% | -63% | 14% of 913 | +70% |
| yes | 1221 | 1202 | -4% | -0% | 1114 | -8% | -1% | 844 | -5% | +0% | 6% of 1203 | +81816% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 935 | 912 | -22% | -43% | 812 | -38% | -59% | 441 | -38% | -63% | 15% of 914 | +68% |
| yes | 1221 | 1202 | -6% | -0% | 1110 | -9% | -1% | 826 | -5% | +0% | 5% of 1202 | +82112% |
