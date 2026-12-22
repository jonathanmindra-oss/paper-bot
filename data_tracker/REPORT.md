# Coin tracker

Updated 2026-12-22 08:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15331 (each once, at first sight)
- Scam filter: 10754 pass, 4577 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4254 | 4251 | -17% | -5% | 4225 | -28% | -20% | 4130 | -31% | -33% | 20% of 4251 | +21624% |
| soltracker | 10105 | 10079 | -18% | -51% | 9989 | -31% | -60% | 9591 | -33% | -64% | 16% of 10086 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15331 | 15298 | -17% | -40% | 15185 | -29% | -56% | 14700 | -32% | -62% | 18% of 15309 | +6090% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4577 | 4566 | -12% | -32% | 4522 | -37% | -60% | 4367 | -39% | -65% | 23% of 4570 | +20241% |
| pass | 10754 | 10732 | -19% | -42% | 10663 | -26% | -55% | 10333 | -30% | -60% | 16% of 10739 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11481 | 11453 | -19% | -51% | 11357 | -32% | -61% | 10934 | -35% | -65% | 17% of 11461 | +104% |
| yes | 3850 | 3845 | -10% | -1% | 3828 | -22% | -7% | 3766 | -26% | -14% | 23% of 3848 | +23855% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11051 | 11021 | -17% | -48% | 10934 | -30% | -59% | 10544 | -33% | -63% | 18% of 11032 | +104% |
| yes | 4254 | 4251 | -17% | -5% | 4225 | -28% | -20% | 4130 | -31% | -33% | 20% of 4251 | +21624% |
