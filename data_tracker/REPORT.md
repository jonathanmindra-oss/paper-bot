# Coin tracker

Updated 2026-12-13 04:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9909 (each once, at first sight)
- Scam filter: 7258 pass, 2651 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3241 | 3234 | -15% | -2% | 3198 | -23% | -9% | 3102 | -27% | -15% | 17% of 3234 | +28543% |
| soltracker | 5641 | 5620 | -17% | -50% | 5514 | -31% | -60% | 5160 | -35% | -64% | 15% of 5623 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9909 | 9878 | -15% | -29% | 9737 | -28% | -53% | 9292 | -32% | -58% | 18% of 9885 | +9440% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2651 | 2642 | -8% | -9% | 2594 | -35% | -54% | 2443 | -36% | -60% | 23% of 2643 | +35207% |
| pass | 7258 | 7236 | -18% | -35% | 7143 | -25% | -53% | 6849 | -31% | -58% | 17% of 7242 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6770 | 6747 | -19% | -50% | 6634 | -32% | -60% | 6249 | -36% | -65% | 17% of 6751 | +101% |
| yes | 3139 | 3131 | -8% | -1% | 3103 | -19% | -4% | 3043 | -24% | -10% | 21% of 3134 | +29411% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6642 | 6618 | -16% | -44% | 6513 | -30% | -58% | 6164 | -34% | -62% | 19% of 6625 | +101% |
| yes | 3241 | 3234 | -15% | -2% | 3198 | -23% | -9% | 3102 | -27% | -15% | 17% of 3234 | +28543% |
