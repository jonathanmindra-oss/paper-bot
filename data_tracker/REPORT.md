# Coin tracker

Updated 2026-12-20 10:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14162 (each once, at first sight)
- Scam filter: 9988 pass, 4174 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4039 | 4036 | -16% | -4% | 4022 | -28% | -17% | 3939 | -32% | -28% | 20% of 4036 | +22711% |
| soltracker | 9133 | 9107 | -19% | -51% | 9035 | -30% | -60% | 8663 | -35% | -64% | 16% of 9114 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14162 | 14129 | -17% | -39% | 14043 | -29% | -56% | 13593 | -34% | -61% | 18% of 14140 | +6577% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4174 | 4159 | -12% | -30% | 4124 | -37% | -60% | 3960 | -41% | -65% | 23% of 4163 | +22184% |
| pass | 9988 | 9970 | -19% | -40% | 9919 | -26% | -55% | 9633 | -31% | -60% | 16% of 9977 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10449 | 10422 | -20% | -51% | 10349 | -32% | -61% | 9949 | -37% | -65% | 17% of 10430 | +104% |
| yes | 3713 | 3707 | -10% | -1% | 3694 | -22% | -6% | 3644 | -27% | -14% | 22% of 3710 | +24718% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10097 | 10067 | -17% | -48% | 9995 | -30% | -59% | 9628 | -35% | -63% | 18% of 10078 | +104% |
| yes | 4039 | 4036 | -16% | -4% | 4022 | -28% | -17% | 3939 | -32% | -28% | 20% of 4036 | +22711% |
