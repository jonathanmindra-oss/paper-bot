# Coin tracker

Updated 2026-12-19 10:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13602 (each once, at first sight)
- Scam filter: 9638 pass, 3964 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3940 | 3937 | -16% | -3% | 3921 | -27% | -15% | 3834 | -32% | -27% | 19% of 3937 | +23294% |
| soltracker | 8667 | 8640 | -19% | -51% | 8587 | -31% | -60% | 8229 | -37% | -65% | 16% of 8647 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13602 | 13568 | -17% | -38% | 13499 | -29% | -56% | 13059 | -35% | -61% | 18% of 13579 | +6837% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3964 | 3950 | -12% | -29% | 3920 | -39% | -60% | 3767 | -42% | -65% | 23% of 3954 | +23328% |
| pass | 9638 | 9618 | -19% | -40% | 9579 | -25% | -55% | 9292 | -32% | -60% | 16% of 9625 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9954 | 9926 | -20% | -51% | 9870 | -32% | -61% | 9485 | -38% | -65% | 17% of 9934 | +102% |
| yes | 3648 | 3642 | -9% | -1% | 3629 | -22% | -6% | 3574 | -26% | -13% | 22% of 3645 | +25159% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9636 | 9605 | -17% | -48% | 9552 | -30% | -59% | 9199 | -36% | -63% | 18% of 9616 | +102% |
| yes | 3940 | 3937 | -16% | -3% | 3921 | -27% | -15% | 3834 | -32% | -27% | 19% of 3937 | +23294% |
