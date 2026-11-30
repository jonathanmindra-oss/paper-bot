# Coin tracker

Updated 2026-11-30 21:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1387 (each once, at first sight)
- Scam filter: 913 pass, 474 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 117 | 111 | -29% | -24% | 82 | -44% | -51% | 0 | - | - | 29% of 113 | +51% |
| jup_trend | 889 | 861 | -3% | -0% | 729 | -3% | -1% | 0 | - | - | 2% of 861 | +125013% |
| soltracker | 404 | 382 | -17% | -45% | 273 | -30% | -58% | 0 | - | - | 10% of 382 | +82% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1387 | 1332 | -9% | -1% | 1072 | -13% | -3% | 0 | - | - | 7% of 1334 | +85038% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 474 | 459 | -0% | -0% | 385 | -11% | -1% | 0 | - | - | 9% of 459 | +236736% |
| pass | 913 | 873 | -13% | -2% | 687 | -14% | -4% | 0 | - | - | 5% of 875 | +25% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 484 | 454 | -21% | -46% | 325 | -33% | -59% | 0 | - | - | 12% of 455 | +75% |
| yes | 903 | 878 | -2% | -0% | 747 | -4% | -1% | 0 | - | - | 4% of 879 | +122003% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 498 | 471 | -19% | -43% | 343 | -33% | -58% | 0 | - | - | 15% of 473 | +76% |
| yes | 889 | 861 | -3% | -0% | 729 | -3% | -1% | 0 | - | - | 2% of 861 | +125013% |
