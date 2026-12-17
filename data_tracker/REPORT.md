# Coin tracker

Updated 2026-12-17 05:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12332 (each once, at first sight)
- Scam filter: 8792 pass, 3540 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3692 | 3689 | -15% | -3% | 3662 | -26% | -13% | 3580 | -30% | -21% | 19% of 3689 | +24936% |
| soltracker | 7630 | 7608 | -18% | -51% | 7503 | -30% | -61% | 7115 | -35% | -65% | 16% of 7614 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12332 | 12303 | -16% | -36% | 12171 | -28% | -55% | 11704 | -33% | -60% | 18% of 12313 | +7573% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3540 | 3531 | -11% | -24% | 3484 | -38% | -60% | 3310 | -40% | -64% | 23% of 3534 | +26242% |
| pass | 8792 | 8772 | -19% | -39% | 8687 | -24% | -54% | 8394 | -30% | -59% | 16% of 8779 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8858 | 8833 | -19% | -51% | 8724 | -31% | -61% | 8313 | -36% | -65% | 17% of 8840 | +103% |
| yes | 3474 | 3470 | -9% | -1% | 3447 | -20% | -5% | 3391 | -25% | -12% | 22% of 3473 | +26484% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8614 | 8588 | -17% | -47% | 8483 | -29% | -59% | 8098 | -34% | -63% | 18% of 8598 | +103% |
| yes | 3692 | 3689 | -15% | -3% | 3662 | -26% | -13% | 3580 | -30% | -21% | 19% of 3689 | +24936% |
