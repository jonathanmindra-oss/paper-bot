# Coin tracker

Updated 2026-12-20 19:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14410 (each once, at first sight)
- Scam filter: 10154 pass, 4256 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4073 | 4067 | -16% | -4% | 4046 | -28% | -17% | 3967 | -32% | -29% | 20% of 4067 | +22576% |
| soltracker | 9349 | 9317 | -19% | -51% | 9187 | -30% | -60% | 8831 | -34% | -64% | 15% of 9324 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14410 | 14368 | -17% | -39% | 14219 | -29% | -56% | 13788 | -33% | -61% | 18% of 14379 | +6497% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4256 | 4243 | -12% | -31% | 4194 | -37% | -60% | 4037 | -38% | -65% | 23% of 4247 | +21815% |
| pass | 10154 | 10125 | -19% | -41% | 10025 | -26% | -55% | 9751 | -31% | -60% | 16% of 10132 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10680 | 10644 | -20% | -51% | 10504 | -32% | -61% | 10128 | -35% | -65% | 17% of 10652 | +104% |
| yes | 3730 | 3724 | -10% | -1% | 3715 | -22% | -6% | 3660 | -26% | -14% | 22% of 3727 | +24578% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10311 | 10275 | -17% | -48% | 10147 | -30% | -59% | 9795 | -33% | -63% | 18% of 10286 | +104% |
| yes | 4073 | 4067 | -16% | -4% | 4046 | -28% | -17% | 3967 | -32% | -29% | 20% of 4067 | +22576% |
