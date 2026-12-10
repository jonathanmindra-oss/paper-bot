# Coin tracker

Updated 2026-12-10 10:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8217 (each once, at first sight)
- Scam filter: 6032 pass, 2185 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2823 | 2820 | -13% | -1% | 2801 | -20% | -6% | 2696 | -24% | -10% | 15% of 2820 | +32578% |
| soltracker | 4341 | 4315 | -17% | -49% | 4234 | -29% | -59% | 3884 | -40% | -64% | 15% of 4318 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8217 | 8184 | -14% | -20% | 8085 | -26% | -48% | 7637 | -33% | -55% | 18% of 8191 | +11347% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2185 | 2177 | -6% | -4% | 2158 | -32% | -40% | 2045 | -33% | -53% | 22% of 2178 | +42292% |
| pass | 6032 | 6007 | -17% | -28% | 5927 | -23% | -50% | 5592 | -34% | -55% | 16% of 6013 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5357 | 5330 | -18% | -48% | 5243 | -30% | -59% | 4859 | -40% | -64% | 17% of 5334 | +100% |
| yes | 2860 | 2854 | -8% | -0% | 2842 | -18% | -3% | 2778 | -22% | -8% | 19% of 2857 | +32104% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5368 | 5338 | -15% | -41% | 5258 | -28% | -56% | 4927 | -39% | -61% | 19% of 5345 | +98% |
| yes | 2823 | 2820 | -13% | -1% | 2801 | -20% | -6% | 2696 | -24% | -10% | 15% of 2820 | +32578% |
