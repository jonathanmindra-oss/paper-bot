# Coin tracker

Updated 2026-12-13 02:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9874 (each once, at first sight)
- Scam filter: 7235 pass, 2639 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3232 | 3226 | -15% | -2% | 3190 | -23% | -9% | 3095 | -27% | -15% | 17% of 3226 | +28614% |
| soltracker | 5614 | 5582 | -17% | -50% | 5463 | -31% | -60% | 5143 | -35% | -64% | 15% of 5585 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9874 | 9832 | -15% | -29% | 9678 | -28% | -53% | 9269 | -32% | -58% | 18% of 9839 | +9497% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2639 | 2621 | -8% | -8% | 2567 | -35% | -53% | 2435 | -36% | -60% | 23% of 2622 | +35577% |
| pass | 7235 | 7211 | -18% | -34% | 7111 | -25% | -53% | 6834 | -31% | -58% | 17% of 7217 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6741 | 6708 | -18% | -49% | 6580 | -32% | -60% | 6231 | -36% | -65% | 17% of 6712 | +102% |
| yes | 3133 | 3124 | -8% | -1% | 3098 | -19% | -4% | 3038 | -23% | -10% | 21% of 3127 | +29458% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6616 | 6580 | -16% | -44% | 6462 | -30% | -58% | 6148 | -35% | -62% | 19% of 6587 | +101% |
| yes | 3232 | 3226 | -15% | -2% | 3190 | -23% | -9% | 3095 | -27% | -15% | 17% of 3226 | +28614% |
