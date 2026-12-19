# Coin tracker

Updated 2026-12-19 11:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13610 (each once, at first sight)
- Scam filter: 9643 pass, 3967 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3941 | 3939 | -16% | -3% | 3925 | -27% | -15% | 3837 | -32% | -27% | 19% of 3939 | +23271% |
| soltracker | 8674 | 8660 | -19% | -51% | 8588 | -31% | -60% | 8230 | -37% | -65% | 16% of 8667 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13610 | 13590 | -17% | -38% | 13504 | -29% | -56% | 13063 | -35% | -61% | 18% of 13601 | +6834% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3967 | 3959 | -12% | -29% | 3923 | -39% | -60% | 3767 | -42% | -65% | 23% of 3963 | +23310% |
| pass | 9643 | 9631 | -19% | -40% | 9581 | -25% | -55% | 9296 | -32% | -60% | 16% of 9638 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9962 | 9946 | -20% | -51% | 9872 | -32% | -61% | 9487 | -38% | -65% | 17% of 9954 | +102% |
| yes | 3648 | 3644 | -9% | -1% | 3632 | -22% | -6% | 3576 | -26% | -13% | 22% of 3647 | +25139% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9643 | 9625 | -17% | -48% | 9553 | -30% | -59% | 9200 | -36% | -63% | 18% of 9636 | +102% |
| yes | 3941 | 3939 | -16% | -3% | 3925 | -27% | -15% | 3837 | -32% | -27% | 19% of 3939 | +23271% |
