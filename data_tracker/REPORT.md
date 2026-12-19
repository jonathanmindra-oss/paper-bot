# Coin tracker

Updated 2026-12-19 12:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13623 (each once, at first sight)
- Scam filter: 9651 pass, 3972 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3942 | 3941 | -16% | -3% | 3929 | -27% | -15% | 3842 | -32% | -27% | 19% of 3941 | +23247% |
| soltracker | 8686 | 8667 | -19% | -51% | 8598 | -31% | -60% | 8257 | -37% | -65% | 16% of 8674 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13623 | 13599 | -17% | -38% | 13518 | -29% | -56% | 13095 | -35% | -61% | 18% of 13610 | +6827% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3972 | 3963 | -12% | -29% | 3926 | -39% | -60% | 3778 | -42% | -65% | 23% of 3967 | +23292% |
| pass | 9651 | 9636 | -19% | -40% | 9592 | -25% | -55% | 9317 | -32% | -60% | 16% of 9643 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9974 | 9954 | -20% | -51% | 9883 | -32% | -61% | 9517 | -38% | -65% | 17% of 9962 | +102% |
| yes | 3649 | 3645 | -9% | -1% | 3635 | -22% | -6% | 3578 | -26% | -13% | 22% of 3648 | +25118% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9655 | 9632 | -17% | -48% | 9563 | -30% | -59% | 9227 | -36% | -63% | 18% of 9643 | +102% |
| yes | 3942 | 3941 | -16% | -3% | 3929 | -27% | -15% | 3842 | -32% | -27% | 19% of 3941 | +23247% |
