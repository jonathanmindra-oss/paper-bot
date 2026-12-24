# Coin tracker

Updated 2026-12-24 10:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16722 (each once, at first sight)
- Scam filter: 11617 pass, 5105 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4526 | 4525 | -17% | -6% | 4509 | -29% | -26% | 4396 | -33% | -40% | 21% of 4525 | +20269% |
| soltracker | 11238 | 11214 | -18% | -51% | 11123 | -31% | -60% | 10665 | -34% | -64% | 16% of 11221 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16722 | 16693 | -17% | -42% | 16588 | -30% | -57% | 16020 | -33% | -62% | 18% of 16704 | +5585% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5105 | 5091 | -13% | -37% | 5047 | -38% | -60% | 4821 | -39% | -65% | 23% of 5095 | +18148% |
| pass | 11617 | 11602 | -19% | -43% | 11541 | -26% | -56% | 11199 | -30% | -61% | 16% of 11609 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12684 | 12659 | -19% | -51% | 12564 | -32% | -61% | 12074 | -35% | -65% | 17% of 12667 | +105% |
| yes | 4038 | 4034 | -10% | -1% | 4024 | -23% | -8% | 3946 | -26% | -17% | 23% of 4037 | +22698% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12170 | 12142 | -17% | -49% | 12053 | -30% | -59% | 11598 | -33% | -63% | 17% of 12153 | +105% |
| yes | 4526 | 4525 | -17% | -6% | 4509 | -29% | -26% | 4396 | -33% | -40% | 21% of 4525 | +20269% |
