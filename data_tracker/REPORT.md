# Coin tracker

Updated 2026-12-21 02:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14580 (each once, at first sight)
- Scam filter: 10254 pass, 4326 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4104 | 4101 | -16% | -4% | 4074 | -27% | -18% | 4009 | -32% | -30% | 20% of 4101 | +22423% |
| soltracker | 9489 | 9458 | -18% | -51% | 9344 | -30% | -60% | 9004 | -34% | -64% | 16% of 9465 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14580 | 14542 | -17% | -39% | 14402 | -29% | -56% | 13999 | -33% | -61% | 18% of 14553 | +6416% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4326 | 4311 | -11% | -31% | 4252 | -37% | -60% | 4114 | -38% | -65% | 23% of 4315 | +21519% |
| pass | 10254 | 10231 | -19% | -41% | 10150 | -26% | -55% | 9885 | -31% | -60% | 16% of 10238 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10826 | 10794 | -19% | -51% | 10674 | -31% | -61% | 10314 | -36% | -65% | 17% of 10802 | +104% |
| yes | 3754 | 3748 | -10% | -1% | 3728 | -22% | -6% | 3685 | -27% | -14% | 23% of 3751 | +24493% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10450 | 10415 | -17% | -48% | 10302 | -29% | -59% | 9964 | -34% | -63% | 18% of 10426 | +104% |
| yes | 4104 | 4101 | -16% | -4% | 4074 | -27% | -18% | 4009 | -32% | -30% | 20% of 4101 | +22423% |
