# Coin tracker

Updated 2026-12-02 01:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2446 (each once, at first sight)
- Scam filter: 1700 pass, 746 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 285 | 278 | -20% | -25% | 246 | -42% | -51% | 138 | -51% | -68% | 29% of 280 | +58% |
| jup_trend | 1348 | 1334 | -7% | -0% | 1231 | -12% | -1% | 971 | -8% | -0% | 6% of 1334 | +74043% |
| soltracker | 882 | 857 | -15% | -46% | 775 | -35% | -59% | 500 | -39% | -61% | 12% of 857 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2446 | 2402 | -11% | -2% | 2193 | -22% | -9% | 1574 | -20% | -10% | 10% of 2404 | +41593% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 746 | 739 | -1% | -0% | 693 | -16% | -2% | 525 | -15% | -2% | 12% of 739 | +131540% |
| pass | 1700 | 1663 | -15% | -6% | 1500 | -25% | -15% | 1049 | -23% | -19% | 9% of 1665 | +37% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1097 | 1065 | -18% | -48% | 963 | -37% | -60% | 597 | -42% | -63% | 14% of 1066 | +70% |
| yes | 1349 | 1337 | -4% | -0% | 1230 | -10% | -1% | 977 | -7% | -0% | 7% of 1338 | +74102% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1098 | 1068 | -15% | -43% | 962 | -35% | -58% | 603 | -41% | -62% | 15% of 1070 | +69% |
| yes | 1348 | 1334 | -7% | -0% | 1231 | -12% | -1% | 971 | -8% | -0% | 6% of 1334 | +74043% |
