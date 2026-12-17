# Coin tracker

Updated 2026-12-17 17:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12602 (each once, at first sight)
- Scam filter: 8967 pass, 3635 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3736 | 3731 | -16% | -3% | 3705 | -26% | -13% | 3625 | -30% | -22% | 19% of 3731 | +24647% |
| soltracker | 7861 | 7823 | -18% | -51% | 7730 | -30% | -61% | 7349 | -36% | -65% | 16% of 7830 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12602 | 12556 | -17% | -37% | 12437 | -28% | -55% | 11982 | -33% | -61% | 18% of 12567 | +7413% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3635 | 3619 | -11% | -26% | 3580 | -38% | -60% | 3410 | -41% | -64% | 23% of 3623 | +25535% |
| pass | 8967 | 8937 | -19% | -39% | 8857 | -24% | -54% | 8572 | -31% | -59% | 16% of 8944 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9097 | 9056 | -19% | -51% | 8957 | -31% | -61% | 8559 | -37% | -65% | 17% of 9064 | +104% |
| yes | 3505 | 3500 | -9% | -1% | 3480 | -21% | -5% | 3423 | -25% | -12% | 22% of 3503 | +26233% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8840 | 8799 | -17% | -47% | 8706 | -29% | -59% | 8331 | -35% | -63% | 18% of 8810 | +104% |
| yes | 3736 | 3731 | -16% | -3% | 3705 | -26% | -13% | 3625 | -30% | -22% | 19% of 3731 | +24647% |
