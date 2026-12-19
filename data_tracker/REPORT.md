# Coin tracker

Updated 2026-12-19 01:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13465 (each once, at first sight)
- Scam filter: 9551 pass, 3914 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3902 | 3895 | -16% | -3% | 3866 | -27% | -15% | 3795 | -32% | -26% | 19% of 3895 | +23624% |
| soltracker | 8568 | 8540 | -19% | -51% | 8400 | -31% | -61% | 8024 | -36% | -65% | 16% of 8547 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13465 | 13426 | -17% | -38% | 13260 | -29% | -56% | 12818 | -34% | -61% | 18% of 13437 | +6958% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3914 | 3900 | -13% | -29% | 3836 | -39% | -60% | 3686 | -41% | -65% | 23% of 3904 | +23837% |
| pass | 9551 | 9526 | -19% | -40% | 9424 | -25% | -55% | 9132 | -31% | -60% | 16% of 9533 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9845 | 9812 | -20% | -51% | 9669 | -32% | -61% | 9269 | -37% | -65% | 17% of 9820 | +102% |
| yes | 3620 | 3614 | -9% | -1% | 3591 | -22% | -6% | 3549 | -26% | -13% | 22% of 3617 | +25425% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9537 | 9505 | -18% | -48% | 9368 | -30% | -59% | 8997 | -36% | -63% | 18% of 9516 | +102% |
| yes | 3902 | 3895 | -16% | -3% | 3866 | -27% | -15% | 3795 | -32% | -26% | 19% of 3895 | +23624% |
