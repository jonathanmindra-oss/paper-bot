# Coin tracker

Updated 2026-12-01 18:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2139 (each once, at first sight)
- Scam filter: 1456 pass, 683 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 236 | 225 | -23% | -25% | 195 | -47% | -57% | 100 | -51% | -68% | 30% of 227 | +55% |
| jup_trend | 1212 | 1191 | -6% | -0% | 1096 | -9% | -1% | 803 | -4% | +0% | 5% of 1191 | +83161% |
| soltracker | 750 | 729 | -22% | -47% | 644 | -36% | -59% | 347 | -34% | -61% | 12% of 729 | +72% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2139 | 2088 | -13% | -2% | 1894 | -21% | -7% | 1232 | -16% | -6% | 10% of 2090 | +48152% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 683 | 668 | -5% | -0% | 627 | -15% | -1% | 429 | -11% | -1% | 12% of 668 | +145382% |
| pass | 1456 | 1420 | -16% | -4% | 1267 | -23% | -12% | 803 | -18% | -11% | 9% of 1422 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 926 | 896 | -25% | -48% | 792 | -39% | -61% | 413 | -37% | -63% | 14% of 897 | +71% |
| yes | 1213 | 1192 | -4% | -0% | 1102 | -8% | -1% | 819 | -5% | +0% | 6% of 1193 | +82707% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 927 | 897 | -22% | -43% | 798 | -37% | -59% | 429 | -37% | -62% | 16% of 899 | +69% |
| yes | 1212 | 1191 | -6% | -0% | 1096 | -9% | -1% | 803 | -4% | +0% | 5% of 1191 | +83161% |
