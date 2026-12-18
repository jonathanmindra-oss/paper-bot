# Coin tracker

Updated 2026-12-18 16:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13196 (each once, at first sight)
- Scam filter: 9381 pass, 3815 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3853 | 3849 | -16% | -3% | 3833 | -27% | -15% | 3727 | -31% | -24% | 19% of 3849 | +23827% |
| soltracker | 8343 | 8304 | -19% | -51% | 8219 | -30% | -61% | 7813 | -36% | -65% | 16% of 8311 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13196 | 13149 | -17% | -38% | 13049 | -29% | -56% | 12542 | -34% | -61% | 18% of 13160 | +7069% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3815 | 3803 | -12% | -29% | 3764 | -39% | -60% | 3617 | -41% | -65% | 23% of 3807 | +24291% |
| pass | 9381 | 9346 | -19% | -40% | 9285 | -25% | -55% | 8925 | -31% | -60% | 16% of 9353 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9611 | 9568 | -20% | -51% | 9475 | -32% | -61% | 9045 | -37% | -65% | 17% of 9576 | +102% |
| yes | 3585 | 3581 | -9% | -1% | 3574 | -22% | -6% | 3497 | -26% | -12% | 22% of 3584 | +25546% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9317 | 9274 | -18% | -48% | 9190 | -30% | -59% | 8789 | -36% | -63% | 18% of 9285 | +102% |
| yes | 3853 | 3849 | -16% | -3% | 3833 | -27% | -15% | 3727 | -31% | -24% | 19% of 3849 | +23827% |
