# Coin tracker

Updated 2026-12-17 23:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12811 (each once, at first sight)
- Scam filter: 9125 pass, 3686 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3791 | 3781 | -16% | -3% | 3736 | -26% | -13% | 3666 | -30% | -23% | 19% of 3781 | +24443% |
| soltracker | 8017 | 7978 | -19% | -51% | 7871 | -30% | -61% | 7517 | -36% | -65% | 16% of 7985 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12811 | 12759 | -17% | -37% | 12608 | -28% | -56% | 12189 | -34% | -61% | 18% of 12770 | +7314% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3686 | 3673 | -11% | -27% | 3634 | -38% | -60% | 3488 | -41% | -65% | 23% of 3677 | +25157% |
| pass | 9125 | 9086 | -19% | -39% | 8974 | -24% | -55% | 8701 | -31% | -60% | 16% of 9093 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9263 | 9223 | -20% | -51% | 9106 | -31% | -61% | 8740 | -37% | -65% | 17% of 9231 | +104% |
| yes | 3548 | 3536 | -10% | -1% | 3502 | -21% | -6% | 3449 | -25% | -12% | 22% of 3539 | +26068% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8994 | 8952 | -17% | -48% | 8846 | -29% | -59% | 8497 | -35% | -63% | 18% of 8963 | +104% |
| yes | 3791 | 3781 | -16% | -3% | 3736 | -26% | -13% | 3666 | -30% | -23% | 19% of 3781 | +24443% |
