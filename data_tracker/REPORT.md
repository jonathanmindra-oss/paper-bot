# Coin tracker

Updated 2026-12-18 18:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13249 (each once, at first sight)
- Scam filter: 9415 pass, 3834 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3861 | 3856 | -16% | -3% | 3840 | -27% | -15% | 3737 | -31% | -25% | 19% of 3856 | +23784% |
| soltracker | 8388 | 8370 | -19% | -51% | 8247 | -31% | -61% | 7872 | -36% | -65% | 16% of 8377 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13249 | 13222 | -17% | -38% | 13083 | -29% | -56% | 12610 | -34% | -61% | 18% of 13233 | +7051% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3834 | 3824 | -12% | -29% | 3773 | -39% | -60% | 3636 | -41% | -65% | 23% of 3828 | +24233% |
| pass | 9415 | 9398 | -19% | -40% | 9310 | -25% | -55% | 8974 | -31% | -60% | 16% of 9405 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9658 | 9637 | -20% | -51% | 9506 | -32% | -61% | 9107 | -37% | -65% | 17% of 9645 | +102% |
| yes | 3591 | 3585 | -9% | -1% | 3577 | -22% | -6% | 3503 | -26% | -13% | 22% of 3588 | +25524% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9362 | 9340 | -18% | -48% | 9217 | -30% | -59% | 8847 | -36% | -63% | 18% of 9351 | +102% |
| yes | 3861 | 3856 | -16% | -3% | 3840 | -27% | -15% | 3737 | -31% | -25% | 19% of 3856 | +23784% |
