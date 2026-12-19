# Coin tracker

Updated 2026-12-19 15:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13676 (each once, at first sight)
- Scam filter: 9680 pass, 3996 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3946 | 3944 | -15% | -3% | 3935 | -27% | -15% | 3848 | -32% | -27% | 19% of 3944 | +23212% |
| soltracker | 8736 | 8707 | -19% | -51% | 8642 | -30% | -60% | 8307 | -36% | -64% | 16% of 8714 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13676 | 13641 | -17% | -38% | 13568 | -29% | -56% | 13151 | -35% | -61% | 18% of 13652 | +6803% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3996 | 3981 | -12% | -30% | 3950 | -39% | -60% | 3804 | -42% | -65% | 23% of 3985 | +23152% |
| pass | 9680 | 9660 | -19% | -40% | 9618 | -25% | -55% | 9347 | -32% | -60% | 16% of 9667 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10024 | 9994 | -20% | -51% | 9927 | -32% | -61% | 9570 | -38% | -65% | 17% of 10002 | +103% |
| yes | 3652 | 3647 | -9% | -1% | 3641 | -22% | -6% | 3581 | -26% | -13% | 22% of 3650 | +25077% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9704 | 9671 | -18% | -48% | 9607 | -30% | -59% | 9277 | -36% | -63% | 18% of 9682 | +103% |
| yes | 3946 | 3944 | -15% | -3% | 3935 | -27% | -15% | 3848 | -32% | -27% | 19% of 3944 | +23212% |
