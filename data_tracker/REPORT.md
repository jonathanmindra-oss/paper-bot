# Coin tracker

Updated 2026-12-20 04:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14070 (each once, at first sight)
- Scam filter: 9934 pass, 4136 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4022 | 4020 | -16% | -4% | 3996 | -27% | -16% | 3922 | -32% | -28% | 20% of 4020 | +22858% |
| soltracker | 9058 | 9033 | -19% | -51% | 8918 | -30% | -60% | 8589 | -35% | -64% | 16% of 9040 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14070 | 14039 | -17% | -39% | 13901 | -29% | -56% | 13502 | -34% | -61% | 18% of 14050 | +6643% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4136 | 4124 | -11% | -31% | 4083 | -37% | -60% | 3923 | -41% | -65% | 23% of 4128 | +22405% |
| pass | 9934 | 9915 | -19% | -40% | 9818 | -26% | -55% | 9579 | -31% | -60% | 16% of 9922 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10373 | 10346 | -20% | -51% | 10225 | -31% | -61% | 9872 | -36% | -65% | 17% of 10354 | +104% |
| yes | 3697 | 3693 | -10% | -1% | 3676 | -22% | -6% | 3630 | -27% | -13% | 22% of 3696 | +24839% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10022 | 9993 | -17% | -48% | 9879 | -29% | -59% | 9554 | -35% | -63% | 18% of 10004 | +104% |
| yes | 4022 | 4020 | -16% | -4% | 3996 | -27% | -16% | 3922 | -32% | -28% | 20% of 4020 | +22858% |
