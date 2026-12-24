# Coin tracker

Updated 2026-12-24 08:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16685 (each once, at first sight)
- Scam filter: 11596 pass, 5089 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4524 | 4521 | -17% | -6% | 4499 | -29% | -25% | 4389 | -33% | -40% | 21% of 4521 | +20314% |
| soltracker | 11202 | 11179 | -18% | -51% | 11085 | -31% | -60% | 10637 | -34% | -64% | 16% of 11186 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16685 | 16655 | -17% | -42% | 16540 | -30% | -57% | 15985 | -33% | -62% | 18% of 16666 | +5601% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5089 | 5081 | -13% | -37% | 5031 | -38% | -60% | 4810 | -39% | -65% | 23% of 5085 | +18206% |
| pass | 11596 | 11574 | -19% | -43% | 11509 | -26% | -56% | 11175 | -30% | -61% | 16% of 11581 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12648 | 12623 | -19% | -51% | 12523 | -32% | -61% | 12043 | -35% | -65% | 17% of 12631 | +105% |
| yes | 4037 | 4032 | -10% | -1% | 4017 | -22% | -8% | 3942 | -26% | -17% | 23% of 4035 | +22738% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12135 | 12108 | -17% | -49% | 12015 | -30% | -59% | 11570 | -33% | -63% | 17% of 12119 | +105% |
| yes | 4524 | 4521 | -17% | -6% | 4499 | -29% | -25% | 4389 | -33% | -40% | 21% of 4521 | +20314% |
