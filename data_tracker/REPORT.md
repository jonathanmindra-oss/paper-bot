# Coin tracker

Updated 2026-12-13 00:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9823 (each once, at first sight)
- Scam filter: 7205 pass, 2618 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3219 | 3209 | -14% | -2% | 3175 | -23% | -9% | 3082 | -27% | -15% | 17% of 3209 | +28749% |
| soltracker | 5576 | 5548 | -17% | -50% | 5412 | -30% | -60% | 5104 | -35% | -64% | 15% of 5551 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9823 | 9781 | -15% | -29% | 9613 | -27% | -52% | 9217 | -32% | -58% | 18% of 9788 | +9561% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2618 | 2610 | -8% | -8% | 2543 | -35% | -53% | 2425 | -36% | -60% | 23% of 2611 | +35912% |
| pass | 7205 | 7171 | -18% | -34% | 7070 | -25% | -52% | 6792 | -31% | -58% | 17% of 7177 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6702 | 6670 | -18% | -49% | 6523 | -32% | -60% | 6187 | -36% | -65% | 17% of 6674 | +102% |
| yes | 3121 | 3111 | -8% | -1% | 3090 | -19% | -4% | 3030 | -23% | -9% | 21% of 3114 | +29534% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6578 | 6546 | -15% | -44% | 6412 | -30% | -57% | 6109 | -35% | -62% | 19% of 6553 | +101% |
| yes | 3219 | 3209 | -14% | -2% | 3175 | -23% | -9% | 3082 | -27% | -15% | 17% of 3209 | +28749% |
