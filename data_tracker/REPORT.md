# Coin tracker

Updated 2026-12-09 23:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7977 (each once, at first sight)
- Scam filter: 5849 pass, 2128 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2774 | 2769 | -13% | -1% | 2733 | -20% | -5% | 2650 | -23% | -10% | 14% of 2769 | +33384% |
| soltracker | 4146 | 4116 | -16% | -49% | 4033 | -29% | -60% | 3701 | -40% | -64% | 15% of 4119 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7977 | 7938 | -14% | -19% | 7821 | -26% | -48% | 7410 | -33% | -54% | 18% of 7945 | +11727% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2128 | 2118 | -6% | -4% | 2090 | -32% | -38% | 1974 | -33% | -51% | 22% of 2119 | +43663% |
| pass | 5849 | 5820 | -17% | -26% | 5731 | -23% | -49% | 5436 | -33% | -55% | 16% of 5826 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5146 | 5111 | -17% | -47% | 5019 | -30% | -59% | 4665 | -40% | -64% | 17% of 5115 | +100% |
| yes | 2831 | 2827 | -8% | -0% | 2802 | -17% | -3% | 2745 | -21% | -8% | 19% of 2830 | +32561% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5177 | 5143 | -14% | -40% | 5062 | -28% | -56% | 4746 | -39% | -61% | 20% of 5150 | +98% |
| yes | 2774 | 2769 | -13% | -1% | 2733 | -20% | -5% | 2650 | -23% | -10% | 14% of 2769 | +33384% |
