# Coin tracker

Updated 2026-12-17 22:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12729 (each once, at first sight)
- Scam filter: 9063 pass, 3666 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3770 | 3756 | -16% | -3% | 3727 | -26% | -13% | 3651 | -30% | -23% | 19% of 3756 | +24502% |
| soltracker | 7954 | 7933 | -18% | -51% | 7812 | -30% | -61% | 7464 | -36% | -65% | 16% of 7940 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12729 | 12690 | -17% | -37% | 12541 | -28% | -55% | 12122 | -34% | -61% | 18% of 12701 | +7353% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3666 | 3658 | -11% | -27% | 3616 | -38% | -60% | 3462 | -41% | -64% | 23% of 3662 | +25282% |
| pass | 9063 | 9032 | -19% | -39% | 8925 | -24% | -54% | 8660 | -31% | -60% | 16% of 9039 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9199 | 9174 | -20% | -51% | 9044 | -31% | -61% | 8679 | -37% | -65% | 17% of 9182 | +104% |
| yes | 3530 | 3516 | -10% | -1% | 3497 | -21% | -6% | 3443 | -25% | -12% | 22% of 3519 | +26106% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8933 | 8908 | -17% | -48% | 8788 | -29% | -59% | 8445 | -35% | -63% | 18% of 8919 | +104% |
| yes | 3770 | 3756 | -16% | -3% | 3727 | -26% | -13% | 3651 | -30% | -23% | 19% of 3756 | +24502% |
