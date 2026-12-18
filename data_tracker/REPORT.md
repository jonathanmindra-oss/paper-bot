# Coin tracker

Updated 2026-12-18 18:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13269 (each once, at first sight)
- Scam filter: 9429 pass, 3840 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3866 | 3861 | -16% | -3% | 3843 | -27% | -15% | 3743 | -31% | -25% | 19% of 3861 | +23765% |
| soltracker | 8405 | 8381 | -19% | -51% | 8256 | -31% | -61% | 7884 | -36% | -65% | 16% of 8388 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13269 | 13238 | -17% | -38% | 13095 | -29% | -56% | 12628 | -34% | -61% | 18% of 13249 | +7045% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3840 | 3830 | -12% | -29% | 3777 | -39% | -60% | 3642 | -41% | -65% | 23% of 3834 | +24207% |
| pass | 9429 | 9408 | -19% | -40% | 9318 | -25% | -55% | 8986 | -31% | -60% | 16% of 9415 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9675 | 9650 | -20% | -51% | 9517 | -32% | -61% | 9121 | -37% | -65% | 17% of 9658 | +102% |
| yes | 3594 | 3588 | -9% | -1% | 3578 | -22% | -6% | 3507 | -26% | -13% | 22% of 3591 | +25517% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9377 | 9351 | -18% | -48% | 9226 | -30% | -59% | 8859 | -36% | -63% | 18% of 9362 | +102% |
| yes | 3866 | 3861 | -16% | -3% | 3843 | -27% | -15% | 3743 | -31% | -25% | 19% of 3861 | +23765% |
