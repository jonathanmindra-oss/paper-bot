# Coin tracker

Updated 2026-12-18 06:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12966 (each once, at first sight)
- Scam filter: 9230 pass, 3736 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3818 | 3815 | -16% | -3% | 3792 | -27% | -14% | 3693 | -31% | -24% | 19% of 3815 | +24083% |
| soltracker | 8145 | 8117 | -19% | -51% | 8012 | -30% | -61% | 7634 | -36% | -65% | 16% of 8124 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12966 | 12931 | -17% | -38% | 12803 | -29% | -56% | 12333 | -34% | -61% | 18% of 12942 | +7204% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3736 | 3723 | -12% | -28% | 3682 | -39% | -60% | 3542 | -41% | -65% | 23% of 3727 | +24830% |
| pass | 9230 | 9208 | -19% | -40% | 9121 | -25% | -55% | 8791 | -31% | -60% | 16% of 9215 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9399 | 9369 | -20% | -51% | 9257 | -31% | -61% | 8860 | -37% | -65% | 17% of 9377 | +103% |
| yes | 3567 | 3562 | -10% | -1% | 3546 | -22% | -6% | 3473 | -26% | -12% | 22% of 3565 | +25746% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9122 | 9090 | -17% | -48% | 8985 | -29% | -59% | 8614 | -35% | -63% | 18% of 9101 | +103% |
| yes | 3818 | 3815 | -16% | -3% | 3792 | -27% | -14% | 3693 | -31% | -24% | 19% of 3815 | +24083% |
