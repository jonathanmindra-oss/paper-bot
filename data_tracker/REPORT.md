# Coin tracker

Updated 2026-12-18 10:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13069 (each once, at first sight)
- Scam filter: 9299 pass, 3770 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3836 | 3832 | -16% | -3% | 3814 | -27% | -15% | 3704 | -31% | -24% | 19% of 3832 | +23944% |
| soltracker | 8233 | 8213 | -19% | -51% | 8115 | -30% | -61% | 7712 | -36% | -65% | 16% of 8220 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13069 | 13042 | -17% | -38% | 12928 | -29% | -56% | 12418 | -34% | -61% | 18% of 13053 | +7134% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3770 | 3763 | -12% | -29% | 3722 | -39% | -60% | 3571 | -41% | -65% | 23% of 3767 | +24564% |
| pass | 9299 | 9279 | -19% | -40% | 9206 | -25% | -55% | 8847 | -31% | -60% | 16% of 9286 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9490 | 9469 | -20% | -51% | 9367 | -32% | -61% | 8939 | -37% | -65% | 17% of 9477 | +102% |
| yes | 3579 | 3573 | -9% | -1% | 3561 | -22% | -6% | 3479 | -26% | -12% | 22% of 3576 | +25638% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9207 | 9184 | -18% | -48% | 9088 | -30% | -59% | 8688 | -36% | -63% | 18% of 9195 | +102% |
| yes | 3836 | 3832 | -16% | -3% | 3814 | -27% | -15% | 3704 | -31% | -24% | 19% of 3832 | +23944% |
