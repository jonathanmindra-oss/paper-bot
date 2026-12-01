# Coin tracker

Updated 2026-12-01 18:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2137 (each once, at first sight)
- Scam filter: 1455 pass, 682 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 236 | 225 | -23% | -25% | 195 | -47% | -57% | 98 | -52% | -68% | 30% of 227 | +55% |
| jup_trend | 1210 | 1191 | -6% | -0% | 1096 | -9% | -1% | 797 | -4% | +0% | 5% of 1191 | +83161% |
| soltracker | 750 | 729 | -22% | -47% | 644 | -36% | -59% | 347 | -34% | -61% | 12% of 729 | +72% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2137 | 2088 | -13% | -2% | 1894 | -21% | -7% | 1224 | -16% | -6% | 10% of 2090 | +48152% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 682 | 668 | -5% | -0% | 627 | -15% | -1% | 424 | -12% | -1% | 12% of 668 | +145382% |
| pass | 1455 | 1420 | -16% | -4% | 1267 | -23% | -12% | 800 | -18% | -11% | 9% of 1422 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 926 | 896 | -25% | -48% | 792 | -39% | -61% | 411 | -38% | -63% | 14% of 897 | +71% |
| yes | 1211 | 1192 | -4% | -0% | 1102 | -8% | -1% | 813 | -5% | +0% | 6% of 1193 | +82707% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 927 | 897 | -22% | -43% | 798 | -37% | -59% | 427 | -38% | -62% | 16% of 899 | +69% |
| yes | 1210 | 1191 | -6% | -0% | 1096 | -9% | -1% | 797 | -4% | +0% | 5% of 1191 | +83161% |
