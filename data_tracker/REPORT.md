# Coin tracker

Updated 2026-12-17 10:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12437 (each once, at first sight)
- Scam filter: 8856 pass, 3581 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3704 | 3704 | -15% | -3% | 3689 | -26% | -13% | 3593 | -30% | -22% | 19% of 3704 | +24754% |
| soltracker | 7727 | 7698 | -18% | -51% | 7619 | -29% | -61% | 7203 | -35% | -65% | 16% of 7704 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12437 | 12404 | -16% | -36% | 12314 | -28% | -55% | 11804 | -33% | -61% | 18% of 12414 | +7487% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3581 | 3565 | -11% | -25% | 3533 | -38% | -60% | 3344 | -40% | -64% | 23% of 3568 | +25880% |
| pass | 8856 | 8839 | -19% | -39% | 8781 | -24% | -54% | 8460 | -30% | -59% | 16% of 8846 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8955 | 8925 | -19% | -51% | 8844 | -31% | -61% | 8404 | -36% | -65% | 17% of 8932 | +103% |
| yes | 3482 | 3479 | -9% | -1% | 3470 | -21% | -5% | 3400 | -25% | -12% | 22% of 3482 | +26308% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8707 | 8674 | -17% | -47% | 8599 | -29% | -59% | 8185 | -35% | -63% | 18% of 8684 | +103% |
| yes | 3704 | 3704 | -15% | -3% | 3689 | -26% | -13% | 3593 | -30% | -22% | 19% of 3704 | +24754% |
