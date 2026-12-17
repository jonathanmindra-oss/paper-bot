# Coin tracker

Updated 2026-12-17 16:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12552 (each once, at first sight)
- Scam filter: 8932 pass, 3620 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3729 | 3720 | -16% | -3% | 3704 | -26% | -13% | 3616 | -30% | -22% | 19% of 3720 | +24654% |
| soltracker | 7817 | 7786 | -18% | -51% | 7712 | -30% | -61% | 7310 | -35% | -65% | 16% of 7793 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12552 | 12508 | -16% | -36% | 12418 | -28% | -55% | 11934 | -33% | -61% | 18% of 12519 | +7425% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3620 | 3602 | -11% | -26% | 3571 | -38% | -60% | 3394 | -41% | -64% | 23% of 3606 | +25598% |
| pass | 8932 | 8906 | -19% | -39% | 8847 | -24% | -54% | 8540 | -30% | -59% | 16% of 8913 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9051 | 9016 | -19% | -51% | 8939 | -31% | -61% | 8517 | -37% | -65% | 17% of 9024 | +104% |
| yes | 3501 | 3492 | -9% | -1% | 3479 | -21% | -5% | 3417 | -25% | -12% | 22% of 3495 | +26240% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8797 | 8762 | -17% | -47% | 8688 | -29% | -59% | 8292 | -35% | -63% | 18% of 8773 | +104% |
| yes | 3729 | 3720 | -16% | -3% | 3704 | -26% | -13% | 3616 | -30% | -22% | 19% of 3720 | +24654% |
