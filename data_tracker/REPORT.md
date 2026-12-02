# Coin tracker

Updated 2026-12-02 07:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2614 (each once, at first sight)
- Scam filter: 1818 pass, 796 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 316 | 311 | -21% | -28% | 283 | -42% | -55% | 167 | -50% | -66% | 30% of 313 | +59% |
| jup_trend | 1416 | 1410 | -7% | -0% | 1349 | -9% | -2% | 1065 | -8% | -0% | 6% of 1410 | +67575% |
| soltracker | 956 | 941 | -13% | -46% | 882 | -33% | -58% | 588 | -36% | -62% | 12% of 941 | +86% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2614 | 2588 | -10% | -3% | 2445 | -20% | -11% | 1783 | -20% | -12% | 11% of 2590 | +37320% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 796 | 789 | -2% | -0% | 747 | -16% | -2% | 590 | -17% | -2% | 13% of 789 | +122046% |
| pass | 1818 | 1799 | -14% | -6% | 1698 | -22% | -19% | 1193 | -22% | -23% | 10% of 1801 | +47% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1188 | 1170 | -17% | -48% | 1096 | -36% | -60% | 718 | -40% | -64% | 15% of 1171 | +82% |
| yes | 1426 | 1418 | -4% | -0% | 1349 | -7% | -1% | 1065 | -7% | -0% | 7% of 1419 | +67575% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1198 | 1178 | -14% | -43% | 1096 | -34% | -57% | 718 | -38% | -62% | 16% of 1180 | +82% |
| yes | 1416 | 1410 | -7% | -0% | 1349 | -9% | -2% | 1065 | -8% | -0% | 6% of 1410 | +67575% |
