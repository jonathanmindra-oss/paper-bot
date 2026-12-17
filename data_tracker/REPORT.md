# Coin tracker

Updated 2026-12-17 06:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12351 (each once, at first sight)
- Scam filter: 8802 pass, 3549 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3694 | 3691 | -15% | -3% | 3669 | -26% | -13% | 3580 | -30% | -21% | 19% of 3691 | +24889% |
| soltracker | 7648 | 7624 | -18% | -51% | 7517 | -30% | -61% | 7135 | -35% | -65% | 16% of 7630 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12351 | 12321 | -16% | -36% | 12192 | -28% | -55% | 11724 | -33% | -60% | 18% of 12331 | +7561% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3549 | 3537 | -11% | -25% | 3488 | -38% | -60% | 3316 | -40% | -64% | 23% of 3540 | +26212% |
| pass | 8802 | 8784 | -19% | -39% | 8704 | -24% | -54% | 8408 | -30% | -59% | 16% of 8791 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8875 | 8851 | -19% | -51% | 8742 | -31% | -61% | 8333 | -36% | -65% | 17% of 8858 | +103% |
| yes | 3476 | 3470 | -9% | -1% | 3450 | -21% | -5% | 3391 | -25% | -12% | 22% of 3473 | +26461% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8631 | 8604 | -17% | -47% | 8497 | -29% | -59% | 8118 | -34% | -63% | 18% of 8614 | +103% |
| yes | 3694 | 3691 | -15% | -3% | 3669 | -26% | -13% | 3580 | -30% | -21% | 19% of 3691 | +24889% |
