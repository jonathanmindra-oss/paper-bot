# Coin tracker

Updated 2026-12-18 14:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13137 (each once, at first sight)
- Scam filter: 9341 pass, 3796 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3846 | 3844 | -16% | -3% | 3827 | -27% | -15% | 3716 | -31% | -24% | 19% of 3844 | +23863% |
| soltracker | 8291 | 8260 | -19% | -51% | 8183 | -30% | -61% | 7774 | -36% | -65% | 16% of 8267 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13137 | 13100 | -17% | -38% | 13007 | -29% | -56% | 12492 | -34% | -61% | 18% of 13111 | +7092% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3796 | 3779 | -12% | -29% | 3752 | -39% | -60% | 3595 | -41% | -65% | 23% of 3783 | +24368% |
| pass | 9341 | 9321 | -19% | -40% | 9255 | -25% | -55% | 8897 | -31% | -60% | 16% of 9328 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9554 | 9521 | -20% | -51% | 9437 | -32% | -61% | 9003 | -37% | -65% | 17% of 9529 | +102% |
| yes | 3583 | 3579 | -9% | -1% | 3570 | -22% | -6% | 3489 | -26% | -12% | 22% of 3582 | +25573% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9265 | 9230 | -18% | -48% | 9154 | -30% | -59% | 8750 | -36% | -63% | 18% of 9241 | +102% |
| yes | 3846 | 3844 | -16% | -3% | 3827 | -27% | -15% | 3716 | -31% | -24% | 19% of 3844 | +23863% |
