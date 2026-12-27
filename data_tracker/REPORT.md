# Coin tracker

Updated 2026-12-27 00:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18297 (each once, at first sight)
- Scam filter: 12603 pass, 5694 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4839 | 4830 | -17% | -8% | 4796 | -30% | -31% | 4725 | -34% | -47% | 22% of 4830 | +19061% |
| soltracker | 12519 | 12486 | -19% | -51% | 12374 | -33% | -60% | 12016 | -35% | -64% | 16% of 12493 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18297 | 18252 | -18% | -43% | 18108 | -31% | -57% | 17687 | -34% | -62% | 18% of 18263 | +5123% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5694 | 5678 | -13% | -39% | 5632 | -39% | -61% | 5478 | -41% | -65% | 23% of 5682 | +16274% |
| pass | 12603 | 12574 | -20% | -44% | 12476 | -28% | -56% | 12209 | -31% | -61% | 16% of 12581 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14048 | 14012 | -20% | -51% | 13886 | -34% | -61% | 13513 | -37% | -65% | 17% of 14020 | +102% |
| yes | 4249 | 4240 | -11% | -2% | 4222 | -23% | -9% | 4174 | -27% | -19% | 24% of 4243 | +21638% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13432 | 13396 | -18% | -49% | 13286 | -32% | -59% | 12936 | -35% | -63% | 17% of 13407 | +102% |
| yes | 4839 | 4830 | -17% | -8% | 4796 | -30% | -31% | 4725 | -34% | -47% | 22% of 4830 | +19061% |
