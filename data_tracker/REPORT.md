# Coin tracker

Updated 2026-12-16 23:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12178 (each once, at first sight)
- Scam filter: 8691 pass, 3487 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3661 | 3653 | -15% | -3% | 3622 | -25% | -12% | 3541 | -30% | -21% | 18% of 3653 | +25210% |
| soltracker | 7507 | 7474 | -18% | -51% | 7337 | -29% | -61% | 6998 | -36% | -65% | 16% of 7480 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12178 | 12134 | -16% | -36% | 11967 | -28% | -55% | 11549 | -34% | -60% | 18% of 12144 | +7701% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3487 | 3469 | -10% | -23% | 3402 | -39% | -59% | 3258 | -40% | -64% | 23% of 3472 | +26871% |
| pass | 8691 | 8665 | -19% | -39% | 8565 | -24% | -54% | 8291 | -31% | -59% | 16% of 8672 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8729 | 8690 | -19% | -51% | 8546 | -31% | -61% | 8187 | -37% | -65% | 17% of 8697 | +103% |
| yes | 3449 | 3444 | -9% | -1% | 3421 | -20% | -5% | 3362 | -25% | -12% | 22% of 3447 | +26684% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8491 | 8455 | -17% | -47% | 8319 | -29% | -59% | 7982 | -36% | -63% | 18% of 8465 | +103% |
| yes | 3661 | 3653 | -15% | -3% | 3622 | -25% | -12% | 3541 | -30% | -21% | 18% of 3653 | +25210% |
