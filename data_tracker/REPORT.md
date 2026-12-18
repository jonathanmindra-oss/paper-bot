# Coin tracker

Updated 2026-12-18 19:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13289 (each once, at first sight)
- Scam filter: 9442 pass, 3847 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3870 | 3866 | -16% | -3% | 3845 | -27% | -15% | 3750 | -31% | -25% | 19% of 3866 | +23753% |
| soltracker | 8422 | 8398 | -19% | -51% | 8276 | -31% | -61% | 7908 | -36% | -65% | 16% of 8405 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13289 | 13258 | -17% | -38% | 13117 | -29% | -56% | 12659 | -34% | -61% | 18% of 13269 | +7033% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3847 | 3836 | -12% | -29% | 3786 | -39% | -60% | 3651 | -41% | -65% | 23% of 3840 | +24150% |
| pass | 9442 | 9422 | -19% | -40% | 9331 | -25% | -55% | 9008 | -32% | -60% | 16% of 9429 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9692 | 9667 | -20% | -51% | 9537 | -32% | -61% | 9147 | -38% | -65% | 17% of 9675 | +102% |
| yes | 3597 | 3591 | -9% | -1% | 3580 | -22% | -6% | 3512 | -26% | -13% | 22% of 3594 | +25503% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9393 | 9366 | -18% | -48% | 9246 | -30% | -59% | 8883 | -36% | -63% | 18% of 9377 | +102% |
| yes | 3870 | 3866 | -16% | -3% | 3845 | -27% | -15% | 3750 | -31% | -25% | 19% of 3866 | +23753% |
