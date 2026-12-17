# Coin tracker

Updated 2026-12-17 04:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12313 (each once, at first sight)
- Scam filter: 8779 pass, 3534 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3689 | 3685 | -15% | -3% | 3653 | -26% | -12% | 3575 | -30% | -21% | 19% of 3685 | +24997% |
| soltracker | 7614 | 7586 | -18% | -51% | 7464 | -30% | -61% | 7098 | -35% | -65% | 16% of 7592 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12313 | 12277 | -16% | -36% | 12124 | -28% | -55% | 11682 | -33% | -60% | 18% of 12287 | +7602% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3534 | 3520 | -11% | -24% | 3462 | -38% | -60% | 3301 | -40% | -64% | 23% of 3523 | +26408% |
| pass | 8779 | 8757 | -19% | -39% | 8662 | -24% | -54% | 8381 | -30% | -59% | 16% of 8764 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8840 | 8811 | -19% | -51% | 8680 | -31% | -61% | 8295 | -36% | -65% | 17% of 8818 | +103% |
| yes | 3473 | 3466 | -9% | -1% | 3444 | -20% | -5% | 3387 | -25% | -12% | 22% of 3469 | +26507% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8598 | 8566 | -17% | -47% | 8445 | -29% | -59% | 8081 | -34% | -63% | 18% of 8576 | +103% |
| yes | 3689 | 3685 | -15% | -3% | 3653 | -26% | -12% | 3575 | -30% | -21% | 19% of 3685 | +24997% |
