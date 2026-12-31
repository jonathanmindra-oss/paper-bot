# Coin tracker

Updated 2026-12-31 00:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20667 (each once, at first sight)
- Scam filter: 14102 pass, 6565 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5341 | 5335 | -18% | -11% | 5297 | -31% | -40% | 5207 | -35% | -57% | 23% of 5335 | +17980% |
| soltracker | 14421 | 14397 | -20% | -51% | 14304 | -34% | -60% | 13990 | -37% | -64% | 16% of 14404 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20667 | 20633 | -18% | -44% | 20506 | -32% | -58% | 20106 | -36% | -63% | 18% of 20644 | +4717% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6565 | 6558 | -15% | -41% | 6519 | -40% | -60% | 6379 | -43% | -65% | 23% of 6562 | +14072% |
| pass | 14102 | 14075 | -20% | -44% | 13987 | -29% | -56% | 13727 | -33% | -62% | 16% of 14082 | +356% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16074 | 16049 | -21% | -51% | 15948 | -35% | -60% | 15607 | -38% | -65% | 17% of 16057 | +99% |
| yes | 4593 | 4584 | -11% | -2% | 4558 | -24% | -12% | 4499 | -28% | -21% | 25% of 4587 | +20880% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15300 | 15272 | -19% | -48% | 15183 | -33% | -59% | 14873 | -36% | -63% | 17% of 15283 | +99% |
| yes | 5341 | 5335 | -18% | -11% | 5297 | -31% | -40% | 5207 | -35% | -57% | 23% of 5335 | +17980% |
