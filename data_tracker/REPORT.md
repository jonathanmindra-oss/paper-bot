# Coin tracker

Updated 2026-12-09 22:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7930 (each once, at first sight)
- Scam filter: 5813 pass, 2117 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2765 | 2755 | -13% | -1% | 2723 | -20% | -5% | 2639 | -23% | -10% | 14% of 2755 | +33507% |
| soltracker | 4108 | 4083 | -16% | -49% | 3999 | -29% | -60% | 3664 | -40% | -63% | 15% of 4086 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7930 | 7892 | -14% | -19% | 7778 | -25% | -47% | 7363 | -33% | -54% | 18% of 7899 | +11791% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2117 | 2111 | -6% | -4% | 2078 | -32% | -38% | 1961 | -33% | -51% | 22% of 2112 | +43914% |
| pass | 5813 | 5781 | -17% | -26% | 5700 | -23% | -49% | 5402 | -33% | -55% | 16% of 5787 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5102 | 5075 | -17% | -47% | 4983 | -30% | -59% | 4625 | -40% | -63% | 17% of 5079 | +100% |
| yes | 2828 | 2817 | -8% | -0% | 2795 | -17% | -3% | 2738 | -21% | -8% | 19% of 2820 | +32643% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5139 | 5111 | -14% | -40% | 5029 | -28% | -56% | 4710 | -38% | -61% | 20% of 5118 | +98% |
| yes | 2765 | 2755 | -13% | -1% | 2723 | -20% | -5% | 2639 | -23% | -10% | 14% of 2755 | +33507% |
