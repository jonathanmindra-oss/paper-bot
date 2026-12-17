# Coin tracker

Updated 2026-12-17 17:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12601 (each once, at first sight)
- Scam filter: 8966 pass, 3635 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3735 | 3730 | -16% | -3% | 3704 | -26% | -13% | 3623 | -30% | -22% | 19% of 3730 | +24654% |
| soltracker | 7861 | 7823 | -18% | -51% | 7730 | -30% | -61% | 7349 | -36% | -65% | 16% of 7830 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12601 | 12555 | -17% | -37% | 12436 | -28% | -55% | 11980 | -33% | -61% | 18% of 12566 | +7414% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3635 | 3619 | -11% | -26% | 3580 | -38% | -60% | 3410 | -41% | -64% | 23% of 3623 | +25535% |
| pass | 8966 | 8936 | -19% | -39% | 8856 | -24% | -54% | 8570 | -31% | -59% | 16% of 8943 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9096 | 9056 | -19% | -51% | 8957 | -31% | -61% | 8558 | -37% | -65% | 17% of 9064 | +104% |
| yes | 3505 | 3499 | -9% | -1% | 3479 | -21% | -5% | 3422 | -25% | -12% | 22% of 3502 | +26240% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8840 | 8799 | -17% | -47% | 8706 | -29% | -59% | 8331 | -35% | -63% | 18% of 8810 | +104% |
| yes | 3735 | 3730 | -16% | -3% | 3704 | -26% | -13% | 3623 | -30% | -22% | 19% of 3730 | +24654% |
