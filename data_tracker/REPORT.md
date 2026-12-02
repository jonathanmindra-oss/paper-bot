# Coin tracker

Updated 2026-12-02 00:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2404 (each once, at first sight)
- Scam filter: 1665 pass, 739 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 280 | 273 | -20% | -25% | 236 | -42% | -51% | 133 | -50% | -68% | 29% of 275 | +58% |
| jup_trend | 1334 | 1316 | -7% | -0% | 1217 | -11% | -1% | 956 | -7% | -0% | 6% of 1316 | +74894% |
| soltracker | 857 | 833 | -20% | -46% | 754 | -34% | -59% | 485 | -38% | -61% | 12% of 833 | +72% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2404 | 2357 | -12% | -2% | 2148 | -21% | -8% | 1539 | -20% | -9% | 10% of 2359 | +42463% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 739 | 728 | -5% | -0% | 684 | -15% | -2% | 514 | -15% | -2% | 12% of 728 | +133270% |
| pass | 1665 | 1629 | -16% | -6% | 1464 | -24% | -15% | 1025 | -22% | -18% | 9% of 1631 | +37% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1066 | 1042 | -22% | -48% | 930 | -37% | -60% | 577 | -42% | -63% | 14% of 1043 | +71% |
| yes | 1338 | 1315 | -4% | -0% | 1218 | -9% | -1% | 962 | -7% | -0% | 7% of 1316 | +74831% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1070 | 1041 | -19% | -43% | 931 | -35% | -58% | 583 | -40% | -62% | 15% of 1043 | +69% |
| yes | 1334 | 1316 | -7% | -0% | 1217 | -11% | -1% | 956 | -7% | -0% | 6% of 1316 | +74894% |
