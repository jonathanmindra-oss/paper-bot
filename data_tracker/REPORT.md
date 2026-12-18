# Coin tracker

Updated 2026-12-18 15:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13160 (each once, at first sight)
- Scam filter: 9353 pass, 3807 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3849 | 3846 | -16% | -3% | 3832 | -27% | -15% | 3721 | -31% | -24% | 19% of 3846 | +23833% |
| soltracker | 8311 | 8284 | -19% | -51% | 8215 | -30% | -61% | 7799 | -36% | -65% | 16% of 8291 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13160 | 13126 | -17% | -38% | 13044 | -29% | -56% | 12522 | -34% | -61% | 18% of 13137 | +7072% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3807 | 3792 | -12% | -29% | 3763 | -39% | -60% | 3609 | -41% | -65% | 23% of 3796 | +24297% |
| pass | 9353 | 9334 | -19% | -40% | 9281 | -25% | -55% | 8913 | -31% | -60% | 16% of 9341 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9576 | 9546 | -20% | -51% | 9471 | -32% | -61% | 9029 | -37% | -65% | 17% of 9554 | +102% |
| yes | 3584 | 3580 | -9% | -1% | 3573 | -22% | -6% | 3493 | -26% | -12% | 22% of 3583 | +25553% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9285 | 9254 | -18% | -48% | 9186 | -30% | -59% | 8775 | -36% | -63% | 18% of 9265 | +102% |
| yes | 3849 | 3846 | -16% | -3% | 3832 | -27% | -15% | 3721 | -31% | -24% | 19% of 3846 | +23833% |
