# Coin tracker

Updated 2026-12-09 02:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7484 (each once, at first sight)
- Scam filter: 5490 pass, 1994 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2668 | 2659 | -12% | -1% | 2627 | -19% | -5% | 2530 | -22% | -9% | 14% of 2659 | +34729% |
| soltracker | 3753 | 3731 | -17% | -48% | 3621 | -29% | -59% | 3346 | -39% | -64% | 15% of 3734 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7484 | 7449 | -14% | -17% | 7308 | -25% | -45% | 6941 | -32% | -53% | 18% of 7456 | +12543% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1994 | 1984 | -7% | -3% | 1952 | -32% | -31% | 1872 | -32% | -48% | 21% of 1985 | +46740% |
| pass | 5490 | 5465 | -17% | -24% | 5356 | -23% | -47% | 5069 | -32% | -54% | 17% of 5471 | +75% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4723 | 4696 | -18% | -47% | 4580 | -30% | -58% | 4279 | -39% | -63% | 17% of 4700 | +99% |
| yes | 2761 | 2753 | -8% | -0% | 2728 | -17% | -3% | 2662 | -21% | -7% | 19% of 2756 | +33443% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4802 | 4776 | -15% | -39% | 4667 | -29% | -55% | 4397 | -38% | -61% | 20% of 4783 | +97% |
| yes | 2668 | 2659 | -12% | -1% | 2627 | -19% | -5% | 2530 | -22% | -9% | 14% of 2659 | +34729% |
