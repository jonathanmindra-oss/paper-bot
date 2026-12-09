# Coin tracker

Updated 2026-12-09 23:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7945 (each once, at first sight)
- Scam filter: 5826 pass, 2119 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2769 | 2758 | -13% | -1% | 2728 | -20% | -5% | 2643 | -23% | -10% | 14% of 2758 | +33446% |
| soltracker | 4119 | 4092 | -16% | -49% | 4016 | -29% | -60% | 3676 | -40% | -63% | 15% of 4095 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7945 | 7904 | -14% | -19% | 7799 | -25% | -48% | 7379 | -33% | -54% | 18% of 7911 | +11759% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2119 | 2114 | -6% | -4% | 2082 | -32% | -38% | 1965 | -33% | -51% | 22% of 2115 | +43830% |
| pass | 5826 | 5790 | -17% | -26% | 5717 | -23% | -49% | 5414 | -33% | -55% | 16% of 5796 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5115 | 5084 | -17% | -47% | 5000 | -30% | -59% | 4638 | -40% | -63% | 17% of 5088 | +100% |
| yes | 2830 | 2820 | -8% | -0% | 2799 | -17% | -3% | 2741 | -21% | -8% | 19% of 2823 | +32596% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5150 | 5120 | -14% | -40% | 5045 | -28% | -56% | 4722 | -38% | -61% | 20% of 5127 | +98% |
| yes | 2769 | 2758 | -13% | -1% | 2728 | -20% | -5% | 2643 | -23% | -10% | 14% of 2758 | +33446% |
