# Coin tracker

Updated 2026-12-06 10:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5902 (each once, at first sight)
- Scam filter: 4268 pass, 1634 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1036 | 1028 | -8% | -8% | 1004 | -33% | -31% | 865 | -39% | -47% | 35% of 1032 | +65% |
| jup_trend | 2265 | 2265 | -10% | -1% | 2247 | -16% | -3% | 2127 | -20% | -6% | 11% of 2265 | +40589% |
| soltracker | 2750 | 2736 | -15% | -50% | 2664 | -26% | -59% | 2376 | -39% | -64% | 14% of 2739 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5902 | 5880 | -12% | -11% | 5770 | -22% | -38% | 5237 | -30% | -51% | 17% of 5887 | +15864% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1634 | 1630 | -5% | -2% | 1595 | -28% | -19% | 1443 | -30% | -33% | 18% of 1631 | +57168% |
| pass | 4268 | 4250 | -15% | -18% | 4175 | -20% | -42% | 3794 | -30% | -52% | 16% of 4256 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3483 | 3465 | -16% | -47% | 3379 | -28% | -59% | 2994 | -40% | -64% | 17% of 3469 | +106% |
| yes | 2419 | 2415 | -7% | -0% | 2391 | -14% | -3% | 2243 | -18% | -6% | 16% of 2418 | +38146% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3623 | 3601 | -13% | -40% | 3509 | -26% | -56% | 3096 | -37% | -61% | 20% of 3608 | +103% |
| yes | 2265 | 2265 | -10% | -1% | 2247 | -16% | -3% | 2127 | -20% | -6% | 11% of 2265 | +40589% |
