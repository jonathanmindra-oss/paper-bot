# Coin tracker

Updated 2026-12-17 04:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12322 (each once, at first sight)
- Scam filter: 8786 pass, 3536 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3689 | 3687 | -15% | -3% | 3658 | -26% | -12% | 3578 | -30% | -21% | 19% of 3687 | +24963% |
| soltracker | 7623 | 7597 | -18% | -51% | 7486 | -30% | -61% | 7105 | -35% | -65% | 16% of 7603 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12322 | 12290 | -16% | -36% | 12151 | -28% | -55% | 11692 | -33% | -60% | 18% of 12300 | +7586% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3536 | 3526 | -11% | -24% | 3475 | -38% | -60% | 3305 | -40% | -64% | 23% of 3529 | +26310% |
| pass | 8786 | 8764 | -19% | -39% | 8676 | -24% | -54% | 8387 | -30% | -59% | 16% of 8771 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8849 | 8822 | -19% | -51% | 8706 | -31% | -61% | 8303 | -36% | -65% | 17% of 8829 | +103% |
| yes | 3473 | 3468 | -9% | -1% | 3445 | -20% | -5% | 3389 | -25% | -12% | 22% of 3471 | +26499% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8607 | 8577 | -17% | -47% | 8467 | -29% | -59% | 8088 | -34% | -63% | 18% of 8587 | +103% |
| yes | 3689 | 3687 | -15% | -3% | 3658 | -26% | -12% | 3578 | -30% | -21% | 19% of 3687 | +24963% |
