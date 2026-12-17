# Coin tracker

Updated 2026-12-17 12:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12459 (each once, at first sight)
- Scam filter: 8871 pass, 3588 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3709 | 3704 | -15% | -3% | 3694 | -26% | -13% | 3596 | -30% | -22% | 19% of 3704 | +24720% |
| soltracker | 7744 | 7720 | -18% | -51% | 7644 | -30% | -61% | 7225 | -35% | -65% | 16% of 7727 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12459 | 12426 | -16% | -36% | 12343 | -28% | -55% | 11829 | -33% | -61% | 18% of 12437 | +7469% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3588 | 3577 | -11% | -25% | 3546 | -38% | -60% | 3354 | -40% | -64% | 23% of 3581 | +25785% |
| pass | 8871 | 8849 | -19% | -39% | 8797 | -24% | -54% | 8475 | -30% | -59% | 16% of 8856 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8973 | 8947 | -19% | -51% | 8870 | -31% | -61% | 8427 | -36% | -65% | 17% of 8955 | +103% |
| yes | 3486 | 3479 | -9% | -1% | 3473 | -21% | -5% | 3402 | -25% | -12% | 22% of 3482 | +26286% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8724 | 8696 | -17% | -47% | 8623 | -29% | -59% | 8207 | -35% | -63% | 18% of 8707 | +103% |
| yes | 3709 | 3704 | -15% | -3% | 3694 | -26% | -13% | 3596 | -30% | -22% | 19% of 3704 | +24720% |
