# Coin tracker

Updated 2026-12-24 16:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16868 (each once, at first sight)
- Scam filter: 11699 pass, 5169 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4557 | 4553 | -17% | -6% | 4526 | -29% | -26% | 4429 | -33% | -40% | 21% of 4553 | +20194% |
| soltracker | 11354 | 11316 | -18% | -51% | 11233 | -31% | -60% | 10789 | -33% | -64% | 16% of 11323 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16868 | 16822 | -17% | -42% | 16713 | -30% | -57% | 16177 | -33% | -62% | 18% of 16833 | +5544% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5169 | 5152 | -13% | -37% | 5101 | -38% | -60% | 4883 | -40% | -65% | 23% of 5156 | +17957% |
| pass | 11699 | 11670 | -19% | -43% | 11612 | -26% | -56% | 11294 | -30% | -61% | 16% of 11677 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12809 | 12769 | -19% | -51% | 12678 | -32% | -61% | 12210 | -35% | -65% | 17% of 12777 | +105% |
| yes | 4059 | 4053 | -10% | -1% | 4035 | -23% | -8% | 3967 | -26% | -17% | 23% of 4056 | +22637% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12285 | 12243 | -17% | -49% | 12161 | -30% | -59% | 11722 | -33% | -63% | 17% of 12254 | +104% |
| yes | 4557 | 4553 | -17% | -6% | 4526 | -29% | -26% | 4429 | -33% | -40% | 21% of 4553 | +20194% |
