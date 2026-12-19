# Coin tracker

Updated 2026-12-19 19:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13782 (each once, at first sight)
- Scam filter: 9745 pass, 4037 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3966 | 3961 | -16% | -3% | 3943 | -27% | -15% | 3866 | -32% | -27% | 19% of 3961 | +23165% |
| soltracker | 8822 | 8792 | -19% | -51% | 8690 | -31% | -60% | 8401 | -36% | -64% | 16% of 8799 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13782 | 13743 | -17% | -38% | 13623 | -29% | -56% | 13261 | -34% | -61% | 18% of 13754 | +6776% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4037 | 4024 | -12% | -30% | 3971 | -39% | -60% | 3837 | -41% | -65% | 23% of 4028 | +23031% |
| pass | 9745 | 9719 | -19% | -40% | 9652 | -25% | -55% | 9424 | -32% | -60% | 16% of 9726 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10119 | 10087 | -20% | -51% | 9977 | -32% | -61% | 9670 | -37% | -65% | 17% of 10095 | +103% |
| yes | 3663 | 3656 | -9% | -1% | 3646 | -22% | -6% | 3591 | -26% | -13% | 22% of 3659 | +25043% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9790 | 9756 | -17% | -48% | 9654 | -30% | -59% | 9369 | -36% | -63% | 18% of 9767 | +103% |
| yes | 3966 | 3961 | -16% | -3% | 3943 | -27% | -15% | 3866 | -32% | -27% | 19% of 3961 | +23165% |
