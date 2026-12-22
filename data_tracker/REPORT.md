# Coin tracker

Updated 2026-12-22 09:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15363 (each once, at first sight)
- Scam filter: 10773 pass, 4590 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4255 | 4255 | -17% | -5% | 4230 | -28% | -20% | 4133 | -31% | -33% | 20% of 4255 | +21599% |
| soltracker | 10137 | 10110 | -18% | -51% | 10026 | -31% | -60% | 9620 | -33% | -64% | 16% of 10117 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15363 | 15332 | -17% | -40% | 15225 | -29% | -56% | 14732 | -32% | -62% | 18% of 15343 | +6075% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4590 | 4577 | -12% | -32% | 4540 | -38% | -60% | 4378 | -39% | -65% | 23% of 4581 | +20162% |
| pass | 10773 | 10755 | -19% | -42% | 10685 | -26% | -55% | 10354 | -30% | -60% | 16% of 10762 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11513 | 11485 | -19% | -51% | 11395 | -32% | -61% | 10963 | -35% | -65% | 17% of 11493 | +104% |
| yes | 3850 | 3847 | -10% | -1% | 3830 | -22% | -7% | 3769 | -26% | -14% | 23% of 3850 | +23843% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11082 | 11051 | -17% | -48% | 10969 | -30% | -59% | 10573 | -33% | -63% | 18% of 11062 | +104% |
| yes | 4255 | 4255 | -17% | -5% | 4230 | -28% | -20% | 4133 | -31% | -33% | 20% of 4255 | +21599% |
