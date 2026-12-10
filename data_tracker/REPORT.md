# Coin tracker

Updated 2026-12-10 02:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8040 (each once, at first sight)
- Scam filter: 5895 pass, 2145 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2789 | 2782 | -13% | -1% | 2751 | -21% | -5% | 2668 | -24% | -10% | 14% of 2782 | +33166% |
| soltracker | 4195 | 4169 | -16% | -49% | 4081 | -29% | -60% | 3751 | -40% | -64% | 15% of 4172 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8040 | 8004 | -14% | -20% | 7886 | -26% | -48% | 7478 | -33% | -54% | 18% of 8011 | +11631% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2145 | 2136 | -6% | -4% | 2108 | -32% | -38% | 1993 | -34% | -52% | 21% of 2137 | +43292% |
| pass | 5895 | 5868 | -17% | -27% | 5778 | -23% | -49% | 5485 | -33% | -55% | 16% of 5874 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5199 | 5170 | -17% | -47% | 5072 | -30% | -59% | 4720 | -40% | -64% | 17% of 5174 | +100% |
| yes | 2841 | 2834 | -8% | -0% | 2814 | -17% | -3% | 2758 | -22% | -8% | 19% of 2837 | +32423% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5225 | 5196 | -15% | -40% | 5109 | -28% | -56% | 4796 | -39% | -61% | 19% of 5203 | +98% |
| yes | 2789 | 2782 | -13% | -1% | 2751 | -21% | -5% | 2668 | -24% | -10% | 14% of 2782 | +33166% |
