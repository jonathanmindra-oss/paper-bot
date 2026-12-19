# Coin tracker

Updated 2026-12-19 00:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13453 (each once, at first sight)
- Scam filter: 9545 pass, 3908 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3900 | 3894 | -16% | -3% | 3864 | -27% | -15% | 3794 | -32% | -26% | 19% of 3894 | +23637% |
| soltracker | 8558 | 8540 | -19% | -51% | 8393 | -31% | -61% | 8024 | -36% | -65% | 16% of 8547 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13453 | 13425 | -17% | -38% | 13253 | -29% | -56% | 12817 | -34% | -61% | 18% of 13436 | +6962% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3908 | 3900 | -13% | -29% | 3835 | -39% | -60% | 3686 | -41% | -65% | 23% of 3904 | +23843% |
| pass | 9545 | 9525 | -19% | -40% | 9418 | -25% | -55% | 9131 | -31% | -60% | 16% of 9532 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9833 | 9812 | -20% | -51% | 9662 | -32% | -61% | 9269 | -37% | -65% | 17% of 9820 | +102% |
| yes | 3620 | 3613 | -9% | -1% | 3591 | -22% | -6% | 3548 | -26% | -13% | 22% of 3616 | +25425% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9527 | 9505 | -18% | -48% | 9363 | -30% | -59% | 8997 | -36% | -63% | 18% of 9516 | +102% |
| yes | 3900 | 3894 | -16% | -3% | 3864 | -27% | -15% | 3794 | -32% | -26% | 19% of 3894 | +23637% |
