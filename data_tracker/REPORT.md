# Coin tracker

Updated 2026-12-19 01:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13472 (each once, at first sight)
- Scam filter: 9554 pass, 3918 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3904 | 3898 | -16% | -3% | 3869 | -27% | -15% | 3796 | -32% | -26% | 19% of 3898 | +23606% |
| soltracker | 8573 | 8551 | -19% | -51% | 8417 | -31% | -61% | 8042 | -36% | -65% | 16% of 8558 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13472 | 13440 | -17% | -38% | 13279 | -29% | -56% | 12837 | -34% | -61% | 18% of 13451 | +6948% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3918 | 3903 | -13% | -29% | 3842 | -39% | -60% | 3693 | -41% | -65% | 23% of 3907 | +23800% |
| pass | 9554 | 9537 | -19% | -40% | 9437 | -25% | -55% | 9144 | -32% | -60% | 16% of 9544 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9850 | 9824 | -20% | -51% | 9686 | -32% | -61% | 9287 | -37% | -65% | 17% of 9832 | +102% |
| yes | 3622 | 3616 | -9% | -1% | 3593 | -22% | -6% | 3550 | -26% | -13% | 22% of 3619 | +25411% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9542 | 9516 | -18% | -48% | 9384 | -30% | -59% | 9015 | -36% | -63% | 18% of 9527 | +102% |
| yes | 3904 | 3898 | -16% | -3% | 3869 | -27% | -15% | 3796 | -32% | -26% | 19% of 3898 | +23606% |
