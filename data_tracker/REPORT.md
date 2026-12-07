# Coin tracker

Updated 2026-12-07 07:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6504 (each once, at first sight)
- Scam filter: 4723 pass, 1781 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1187 | 1176 | -9% | -7% | 1133 | -34% | -35% | 1016 | -40% | -49% | 36% of 1180 | +68% |
| jup_trend | 2400 | 2399 | -11% | -1% | 2370 | -16% | -3% | 2256 | -20% | -6% | 12% of 2399 | +38488% |
| soltracker | 3081 | 3061 | -15% | -49% | 2970 | -28% | -60% | 2702 | -39% | -64% | 15% of 3064 | +116% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6504 | 6472 | -12% | -13% | 6310 | -23% | -41% | 5827 | -31% | -51% | 17% of 6479 | +14515% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1781 | 1775 | -5% | -2% | 1747 | -30% | -24% | 1610 | -31% | -38% | 20% of 1776 | +52210% |
| pass | 4723 | 4697 | -15% | -20% | 4563 | -21% | -45% | 4217 | -31% | -53% | 17% of 4703 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3938 | 3913 | -16% | -47% | 3795 | -29% | -59% | 3425 | -40% | -64% | 17% of 3917 | +106% |
| yes | 2566 | 2559 | -7% | -0% | 2515 | -15% | -3% | 2402 | -19% | -6% | 18% of 2562 | +36270% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4090 | 4059 | -13% | -39% | 3926 | -28% | -56% | 3557 | -38% | -61% | 21% of 4066 | +103% |
| yes | 2400 | 2399 | -11% | -1% | 2370 | -16% | -3% | 2256 | -20% | -6% | 12% of 2399 | +38488% |
