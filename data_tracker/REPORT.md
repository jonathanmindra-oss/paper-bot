# Coin tracker

Updated 2026-12-16 22:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12144 (each once, at first sight)
- Scam filter: 8672 pass, 3472 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3653 | 3648 | -15% | -3% | 3616 | -25% | -12% | 3532 | -30% | -21% | 18% of 3648 | +25252% |
| soltracker | 7480 | 7449 | -18% | -51% | 7323 | -29% | -61% | 6969 | -36% | -65% | 16% of 7455 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12144 | 12104 | -16% | -36% | 11947 | -28% | -55% | 11513 | -34% | -60% | 18% of 12114 | +7713% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3472 | 3455 | -11% | -22% | 3398 | -39% | -59% | 3245 | -40% | -64% | 23% of 3458 | +26903% |
| pass | 8672 | 8649 | -19% | -39% | 8549 | -23% | -54% | 8268 | -31% | -59% | 16% of 8656 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8697 | 8664 | -19% | -51% | 8530 | -31% | -61% | 8157 | -37% | -65% | 17% of 8671 | +103% |
| yes | 3447 | 3440 | -9% | -1% | 3417 | -20% | -5% | 3356 | -25% | -11% | 21% of 3443 | +26715% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8465 | 8430 | -17% | -47% | 8305 | -29% | -59% | 7955 | -36% | -63% | 19% of 8440 | +103% |
| yes | 3653 | 3648 | -15% | -3% | 3616 | -25% | -12% | 3532 | -30% | -21% | 18% of 3648 | +25252% |
