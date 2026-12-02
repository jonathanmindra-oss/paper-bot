# Coin tracker

Updated 2026-12-02 00:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2405 (each once, at first sight)
- Scam filter: 1666 pass, 739 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 280 | 274 | -20% | -25% | 236 | -42% | -51% | 133 | -50% | -68% | 29% of 276 | +58% |
| jup_trend | 1335 | 1319 | -7% | -0% | 1218 | -11% | -1% | 958 | -7% | -0% | 6% of 1319 | +74833% |
| soltracker | 857 | 833 | -20% | -46% | 754 | -34% | -59% | 485 | -38% | -61% | 12% of 833 | +72% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2405 | 2361 | -12% | -2% | 2149 | -21% | -8% | 1541 | -20% | -9% | 10% of 2363 | +42443% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 739 | 729 | -5% | -0% | 684 | -15% | -2% | 514 | -15% | -2% | 12% of 729 | +133270% |
| pass | 1666 | 1632 | -16% | -6% | 1465 | -24% | -15% | 1027 | -22% | -18% | 9% of 1634 | +37% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1067 | 1042 | -22% | -48% | 931 | -37% | -60% | 578 | -42% | -63% | 14% of 1043 | +71% |
| yes | 1338 | 1319 | -4% | -0% | 1218 | -9% | -1% | 963 | -7% | -0% | 7% of 1320 | +74831% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1070 | 1042 | -19% | -43% | 931 | -35% | -58% | 583 | -40% | -62% | 15% of 1044 | +69% |
| yes | 1335 | 1319 | -7% | -0% | 1218 | -11% | -1% | 958 | -7% | -0% | 6% of 1319 | +74833% |
