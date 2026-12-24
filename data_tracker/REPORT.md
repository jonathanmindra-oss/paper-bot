# Coin tracker

Updated 2026-12-24 15:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16834 (each once, at first sight)
- Scam filter: 11678 pass, 5156 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4554 | 4549 | -17% | -6% | 4525 | -29% | -26% | 4424 | -33% | -40% | 21% of 4549 | +20198% |
| soltracker | 11323 | 11291 | -18% | -51% | 11216 | -31% | -60% | 10773 | -33% | -64% | 16% of 11298 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16834 | 16793 | -17% | -42% | 16695 | -30% | -57% | 16156 | -33% | -62% | 18% of 16804 | +5550% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5156 | 5133 | -13% | -37% | 5091 | -38% | -60% | 4870 | -39% | -65% | 23% of 5137 | +17992% |
| pass | 11678 | 11660 | -19% | -43% | 11604 | -26% | -56% | 11286 | -30% | -61% | 16% of 11667 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12777 | 12741 | -19% | -51% | 12661 | -32% | -61% | 12191 | -35% | -65% | 17% of 12749 | +105% |
| yes | 4057 | 4052 | -10% | -1% | 4034 | -23% | -8% | 3965 | -26% | -17% | 23% of 4055 | +22642% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12254 | 12218 | -17% | -49% | 12144 | -30% | -59% | 11706 | -33% | -63% | 17% of 12229 | +105% |
| yes | 4554 | 4549 | -17% | -6% | 4525 | -29% | -26% | 4424 | -33% | -40% | 21% of 4549 | +20198% |
