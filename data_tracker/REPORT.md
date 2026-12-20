# Coin tracker

Updated 2026-12-20 12:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14199 (each once, at first sight)
- Scam filter: 10013 pass, 4186 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4043 | 4039 | -16% | -4% | 4030 | -28% | -17% | 3942 | -32% | -28% | 20% of 4039 | +22666% |
| soltracker | 9166 | 9145 | -19% | -51% | 9063 | -30% | -60% | 8677 | -35% | -64% | 16% of 9152 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14199 | 14170 | -17% | -39% | 14079 | -29% | -56% | 13610 | -34% | -61% | 18% of 14181 | +6561% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4186 | 4177 | -12% | -31% | 4140 | -37% | -60% | 3967 | -41% | -65% | 23% of 4181 | +22099% |
| pass | 10013 | 9993 | -19% | -41% | 9939 | -26% | -55% | 9643 | -31% | -60% | 16% of 10000 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10483 | 10460 | -20% | -51% | 10377 | -31% | -61% | 9964 | -36% | -65% | 17% of 10468 | +104% |
| yes | 3716 | 3710 | -10% | -1% | 3702 | -22% | -6% | 3646 | -26% | -14% | 22% of 3713 | +24664% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10130 | 10105 | -17% | -48% | 10023 | -29% | -59% | 9642 | -35% | -63% | 18% of 10116 | +104% |
| yes | 4043 | 4039 | -16% | -4% | 4030 | -28% | -17% | 3942 | -32% | -28% | 20% of 4039 | +22666% |
