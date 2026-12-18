# Coin tracker

Updated 2026-12-18 05:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12952 (each once, at first sight)
- Scam filter: 9221 pass, 3731 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3817 | 3814 | -16% | -3% | 3788 | -27% | -14% | 3692 | -31% | -24% | 19% of 3814 | +24108% |
| soltracker | 8132 | 8113 | -19% | -51% | 7999 | -30% | -61% | 7626 | -36% | -65% | 16% of 8120 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12952 | 12926 | -17% | -38% | 12787 | -29% | -56% | 12324 | -34% | -61% | 18% of 12937 | +7212% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3731 | 3722 | -12% | -28% | 3678 | -39% | -60% | 3537 | -41% | -65% | 23% of 3726 | +24857% |
| pass | 9221 | 9204 | -19% | -40% | 9109 | -25% | -55% | 8787 | -31% | -60% | 16% of 9211 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9386 | 9365 | -20% | -51% | 9244 | -32% | -61% | 8853 | -37% | -65% | 17% of 9373 | +103% |
| yes | 3566 | 3561 | -10% | -1% | 3543 | -22% | -6% | 3471 | -26% | -12% | 22% of 3564 | +25767% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9109 | 9086 | -17% | -48% | 8973 | -29% | -59% | 8606 | -35% | -63% | 18% of 9097 | +103% |
| yes | 3817 | 3814 | -16% | -3% | 3788 | -27% | -14% | 3692 | -31% | -24% | 19% of 3814 | +24108% |
