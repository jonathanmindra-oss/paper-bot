# Coin tracker

Updated 2026-12-24 09:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16704 (each once, at first sight)
- Scam filter: 11609 pass, 5095 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4525 | 4524 | -17% | -6% | 4508 | -29% | -26% | 4393 | -33% | -40% | 21% of 4524 | +20274% |
| soltracker | 11221 | 11195 | -18% | -51% | 11108 | -31% | -60% | 10659 | -34% | -64% | 16% of 11202 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16704 | 16674 | -17% | -42% | 16572 | -30% | -57% | 16011 | -33% | -62% | 18% of 16685 | +5590% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5095 | 5085 | -13% | -37% | 5041 | -38% | -60% | 4817 | -39% | -65% | 23% of 5089 | +18170% |
| pass | 11609 | 11589 | -19% | -43% | 11531 | -26% | -56% | 11194 | -30% | -61% | 16% of 11596 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12667 | 12640 | -19% | -51% | 12549 | -32% | -61% | 12067 | -35% | -65% | 17% of 12648 | +105% |
| yes | 4037 | 4034 | -10% | -1% | 4023 | -23% | -8% | 3944 | -26% | -17% | 23% of 4037 | +22704% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12153 | 12124 | -17% | -49% | 12038 | -30% | -59% | 11592 | -33% | -63% | 17% of 12135 | +105% |
| yes | 4525 | 4524 | -17% | -6% | 4508 | -29% | -26% | 4393 | -33% | -40% | 21% of 4524 | +20274% |
