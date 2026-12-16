# Coin tracker

Updated 2026-12-16 07:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11751 (each once, at first sight)
- Scam filter: 8429 pass, 3322 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3582 | 3580 | -15% | -3% | 3558 | -25% | -12% | 3457 | -29% | -19% | 18% of 3580 | +25662% |
| soltracker | 7156 | 7133 | -18% | -51% | 7047 | -29% | -61% | 6646 | -37% | -65% | 16% of 7139 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11751 | 11722 | -16% | -35% | 11614 | -28% | -55% | 11118 | -34% | -60% | 18% of 11732 | +7932% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3322 | 3316 | -10% | -20% | 3277 | -38% | -58% | 3095 | -40% | -64% | 23% of 3319 | +27893% |
| pass | 8429 | 8406 | -19% | -38% | 8337 | -24% | -54% | 8023 | -32% | -59% | 16% of 8413 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8355 | 8331 | -19% | -51% | 8238 | -31% | -61% | 7809 | -38% | -65% | 17% of 8338 | +104% |
| yes | 3396 | 3391 | -9% | -1% | 3376 | -20% | -5% | 3309 | -25% | -11% | 21% of 3394 | +27039% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8143 | 8116 | -17% | -47% | 8030 | -29% | -58% | 7635 | -36% | -63% | 19% of 8126 | +104% |
| yes | 3582 | 3580 | -15% | -3% | 3558 | -25% | -12% | 3457 | -29% | -19% | 18% of 3580 | +25662% |
