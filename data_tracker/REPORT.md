# Coin tracker

Updated 2026-12-19 16:46 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13723 (each once, at first sight)
- Scam filter: 9712 pass, 4011 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3956 | 3951 | -15% | -3% | 3941 | -27% | -15% | 3854 | -32% | -27% | 19% of 3951 | +23177% |
| soltracker | 8773 | 8744 | -19% | -51% | 8665 | -31% | -60% | 8357 | -36% | -64% | 16% of 8751 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13723 | 13685 | -17% | -38% | 13597 | -29% | -56% | 13207 | -35% | -61% | 18% of 13696 | +6789% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4011 | 4000 | -12% | -30% | 3961 | -39% | -60% | 3817 | -42% | -65% | 23% of 4004 | +23089% |
| pass | 9712 | 9685 | -19% | -40% | 9636 | -25% | -55% | 9390 | -32% | -60% | 16% of 9692 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10067 | 10034 | -20% | -51% | 9952 | -32% | -61% | 9624 | -38% | -65% | 17% of 10042 | +103% |
| yes | 3656 | 3651 | -9% | -1% | 3645 | -22% | -6% | 3583 | -26% | -13% | 22% of 3654 | +25049% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9741 | 9708 | -18% | -48% | 9630 | -30% | -59% | 9327 | -36% | -63% | 18% of 9719 | +103% |
| yes | 3956 | 3951 | -15% | -3% | 3941 | -27% | -15% | 3854 | -32% | -27% | 19% of 3951 | +23177% |
