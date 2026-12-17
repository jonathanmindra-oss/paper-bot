# Coin tracker

Updated 2026-12-17 01:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12243 (each once, at first sight)
- Scam filter: 8739 pass, 3504 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3679 | 3674 | -15% | -3% | 3635 | -26% | -12% | 3561 | -30% | -21% | 18% of 3674 | +25120% |
| soltracker | 7554 | 7529 | -18% | -51% | 7416 | -30% | -61% | 7047 | -35% | -65% | 16% of 7535 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12243 | 12209 | -16% | -36% | 12058 | -28% | -55% | 11617 | -33% | -60% | 18% of 12219 | +7643% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3504 | 3491 | -10% | -24% | 3443 | -39% | -59% | 3279 | -41% | -64% | 23% of 3494 | +26552% |
| pass | 8739 | 8718 | -19% | -39% | 8615 | -24% | -54% | 8338 | -30% | -59% | 16% of 8725 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8779 | 8754 | -19% | -51% | 8626 | -31% | -61% | 8239 | -36% | -65% | 17% of 8761 | +103% |
| yes | 3464 | 3455 | -9% | -1% | 3432 | -20% | -5% | 3378 | -25% | -12% | 22% of 3458 | +26599% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8538 | 8509 | -17% | -47% | 8397 | -29% | -59% | 8030 | -35% | -63% | 18% of 8519 | +103% |
| yes | 3679 | 3674 | -15% | -3% | 3635 | -26% | -12% | 3561 | -30% | -21% | 18% of 3674 | +25120% |
