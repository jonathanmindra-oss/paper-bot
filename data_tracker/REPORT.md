# Coin tracker

Updated 2026-12-19 13:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13632 (each once, at first sight)
- Scam filter: 9657 pass, 3975 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3943 | 3942 | -15% | -3% | 3932 | -27% | -15% | 3844 | -32% | -27% | 19% of 3942 | +23230% |
| soltracker | 8695 | 8674 | -19% | -51% | 8619 | -31% | -60% | 8263 | -37% | -65% | 16% of 8681 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13632 | 13607 | -17% | -38% | 13542 | -29% | -56% | 13103 | -35% | -61% | 18% of 13618 | +6816% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3975 | 3966 | -12% | -29% | 3938 | -39% | -60% | 3780 | -42% | -65% | 23% of 3970 | +23222% |
| pass | 9657 | 9641 | -19% | -40% | 9604 | -25% | -55% | 9323 | -32% | -60% | 16% of 9648 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9983 | 9961 | -20% | -51% | 9904 | -32% | -61% | 9524 | -38% | -65% | 17% of 9969 | +103% |
| yes | 3649 | 3646 | -9% | -1% | 3638 | -22% | -6% | 3579 | -26% | -13% | 22% of 3649 | +25097% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9663 | 9639 | -18% | -48% | 9584 | -30% | -59% | 9233 | -36% | -63% | 18% of 9650 | +103% |
| yes | 3943 | 3942 | -15% | -3% | 3932 | -27% | -15% | 3844 | -32% | -27% | 19% of 3942 | +23230% |
