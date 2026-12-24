# Coin tracker

Updated 2026-12-24 09:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16704 (each once, at first sight)
- Scam filter: 11609 pass, 5095 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4525 | 4523 | -17% | -6% | 4507 | -29% | -26% | 4393 | -33% | -40% | 21% of 4523 | +20278% |
| soltracker | 11221 | 11195 | -18% | -51% | 11093 | -31% | -60% | 10649 | -34% | -64% | 16% of 11202 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16704 | 16673 | -17% | -42% | 16556 | -30% | -57% | 16001 | -33% | -62% | 18% of 16684 | +5596% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5095 | 5085 | -13% | -37% | 5034 | -38% | -60% | 4814 | -39% | -65% | 23% of 5089 | +18195% |
| pass | 11609 | 11588 | -19% | -43% | 11522 | -26% | -56% | 11187 | -30% | -61% | 16% of 11595 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12667 | 12640 | -19% | -51% | 12534 | -32% | -61% | 12057 | -35% | -65% | 17% of 12648 | +105% |
| yes | 4037 | 4033 | -10% | -1% | 4022 | -23% | -8% | 3944 | -26% | -17% | 23% of 4036 | +22710% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12153 | 12124 | -17% | -49% | 12023 | -30% | -59% | 11582 | -33% | -63% | 17% of 12135 | +105% |
| yes | 4525 | 4523 | -17% | -6% | 4507 | -29% | -26% | 4393 | -33% | -40% | 21% of 4523 | +20278% |
