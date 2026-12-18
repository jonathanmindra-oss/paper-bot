# Coin tracker

Updated 2026-12-18 20:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13327 (each once, at first sight)
- Scam filter: 9466 pass, 3861 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3873 | 3870 | -16% | -3% | 3847 | -27% | -15% | 3754 | -31% | -25% | 19% of 3870 | +23741% |
| soltracker | 8458 | 8415 | -19% | -51% | 8292 | -31% | -61% | 7925 | -36% | -65% | 16% of 8422 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13327 | 13278 | -17% | -38% | 13135 | -29% | -56% | 12680 | -34% | -61% | 18% of 13289 | +7023% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3861 | 3843 | -12% | -29% | 3794 | -39% | -60% | 3655 | -41% | -65% | 23% of 3847 | +24099% |
| pass | 9466 | 9435 | -19% | -40% | 9341 | -25% | -55% | 9025 | -32% | -60% | 16% of 9442 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9728 | 9684 | -20% | -51% | 9554 | -32% | -61% | 9165 | -38% | -65% | 17% of 9692 | +102% |
| yes | 3599 | 3594 | -9% | -1% | 3581 | -22% | -6% | 3515 | -26% | -13% | 22% of 3597 | +25496% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9428 | 9382 | -18% | -48% | 9262 | -30% | -59% | 8900 | -36% | -63% | 18% of 9393 | +102% |
| yes | 3873 | 3870 | -16% | -3% | 3847 | -27% | -15% | 3754 | -31% | -25% | 19% of 3870 | +23741% |
