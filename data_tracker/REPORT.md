# Coin tracker

Updated 2026-12-17 08:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12385 (each once, at first sight)
- Scam filter: 8825 pass, 3560 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3700 | 3696 | -15% | -3% | 3680 | -26% | -13% | 3584 | -30% | -21% | 19% of 3696 | +24814% |
| soltracker | 7677 | 7652 | -18% | -51% | 7550 | -30% | -61% | 7161 | -35% | -65% | 16% of 7658 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12385 | 12353 | -16% | -36% | 12236 | -28% | -55% | 11754 | -33% | -60% | 18% of 12363 | +7534% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3560 | 3549 | -11% | -25% | 3501 | -38% | -60% | 3323 | -40% | -64% | 23% of 3552 | +26115% |
| pass | 8825 | 8804 | -19% | -39% | 8735 | -24% | -54% | 8431 | -30% | -59% | 16% of 8811 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8905 | 8879 | -19% | -51% | 8774 | -31% | -61% | 8359 | -36% | -65% | 17% of 8886 | +103% |
| yes | 3480 | 3474 | -9% | -1% | 3462 | -21% | -5% | 3395 | -25% | -12% | 22% of 3477 | +26369% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8659 | 8631 | -17% | -47% | 8530 | -29% | -59% | 8144 | -34% | -63% | 18% of 8641 | +103% |
| yes | 3700 | 3696 | -15% | -3% | 3680 | -26% | -13% | 3584 | -30% | -21% | 19% of 3696 | +24814% |
