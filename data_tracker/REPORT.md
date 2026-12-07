# Coin tracker

Updated 2026-12-07 07:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6499 (each once, at first sight)
- Scam filter: 4719 pass, 1780 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1187 | 1175 | -9% | -7% | 1132 | -34% | -35% | 1015 | -40% | -49% | 36% of 1179 | +68% |
| jup_trend | 2400 | 2399 | -11% | -1% | 2369 | -16% | -3% | 2255 | -20% | -6% | 12% of 2399 | +38504% |
| soltracker | 3076 | 3054 | -15% | -49% | 2970 | -28% | -60% | 2702 | -39% | -64% | 15% of 3057 | +116% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6499 | 6464 | -12% | -13% | 6308 | -23% | -41% | 5825 | -31% | -51% | 17% of 6471 | +14520% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1780 | 1775 | -5% | -2% | 1747 | -30% | -24% | 1610 | -31% | -38% | 20% of 1776 | +52210% |
| pass | 4719 | 4689 | -15% | -20% | 4561 | -21% | -45% | 4215 | -31% | -53% | 17% of 4695 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3933 | 3906 | -16% | -47% | 3794 | -29% | -59% | 3424 | -40% | -64% | 17% of 3910 | +106% |
| yes | 2566 | 2558 | -7% | -0% | 2514 | -15% | -3% | 2401 | -19% | -6% | 18% of 2561 | +36284% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4085 | 4051 | -14% | -40% | 3925 | -28% | -56% | 3556 | -38% | -61% | 21% of 4058 | +103% |
| yes | 2400 | 2399 | -11% | -1% | 2369 | -16% | -3% | 2255 | -20% | -6% | 12% of 2399 | +38504% |
