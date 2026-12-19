# Coin tracker

Updated 2026-12-19 09:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13579 (each once, at first sight)
- Scam filter: 9625 pass, 3954 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3937 | 3933 | -15% | -3% | 3916 | -27% | -15% | 3832 | -32% | -27% | 19% of 3933 | +23324% |
| soltracker | 8647 | 8627 | -19% | -51% | 8583 | -31% | -60% | 8216 | -37% | -65% | 16% of 8634 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13579 | 13551 | -17% | -38% | 13490 | -29% | -56% | 13045 | -35% | -61% | 18% of 13562 | +6841% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3954 | 3944 | -12% | -29% | 3920 | -39% | -60% | 3764 | -42% | -65% | 23% of 3948 | +23328% |
| pass | 9625 | 9607 | -19% | -40% | 9570 | -25% | -55% | 9281 | -32% | -60% | 16% of 9614 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9934 | 9912 | -20% | -51% | 9863 | -32% | -61% | 9472 | -38% | -65% | 17% of 9920 | +102% |
| yes | 3645 | 3639 | -9% | -1% | 3627 | -22% | -6% | 3573 | -26% | -13% | 22% of 3642 | +25173% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9616 | 9592 | -17% | -48% | 9548 | -30% | -59% | 9187 | -36% | -63% | 18% of 9603 | +102% |
| yes | 3937 | 3933 | -15% | -3% | 3916 | -27% | -15% | 3832 | -32% | -27% | 19% of 3933 | +23324% |
