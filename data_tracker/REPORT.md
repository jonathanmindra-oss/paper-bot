# Coin tracker

Updated 2026-12-17 00:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12219 (each once, at first sight)
- Scam filter: 8725 pass, 3494 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3674 | 3665 | -15% | -3% | 3631 | -26% | -12% | 3556 | -30% | -21% | 18% of 3665 | +25148% |
| soltracker | 7535 | 7501 | -18% | -51% | 7381 | -30% | -61% | 7038 | -36% | -65% | 16% of 7507 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12219 | 12172 | -16% | -36% | 12020 | -28% | -55% | 11603 | -34% | -60% | 18% of 12182 | +7667% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3494 | 3484 | -10% | -23% | 3425 | -39% | -59% | 3275 | -41% | -64% | 23% of 3487 | +26691% |
| pass | 8725 | 8688 | -19% | -39% | 8595 | -24% | -54% | 8328 | -31% | -59% | 16% of 8695 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8761 | 8724 | -19% | -51% | 8591 | -31% | -61% | 8229 | -37% | -65% | 17% of 8731 | +103% |
| yes | 3458 | 3448 | -9% | -1% | 3429 | -20% | -5% | 3374 | -25% | -12% | 22% of 3451 | +26622% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8519 | 8481 | -17% | -47% | 8363 | -29% | -59% | 8021 | -36% | -63% | 18% of 8491 | +103% |
| yes | 3674 | 3665 | -15% | -3% | 3631 | -26% | -12% | 3556 | -30% | -21% | 18% of 3665 | +25148% |
