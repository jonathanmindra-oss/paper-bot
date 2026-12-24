# Coin tracker

Updated 2026-12-24 20:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16991 (each once, at first sight)
- Scam filter: 11775 pass, 5216 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4582 | 4576 | -17% | -6% | 4547 | -29% | -26% | 4450 | -32% | -41% | 21% of 4576 | +20101% |
| soltracker | 11452 | 11418 | -18% | -51% | 11293 | -31% | -60% | 10919 | -34% | -64% | 16% of 11425 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16991 | 16947 | -17% | -42% | 16793 | -30% | -57% | 16327 | -33% | -62% | 18% of 16958 | +5518% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5216 | 5198 | -13% | -38% | 5132 | -38% | -60% | 4950 | -40% | -65% | 23% of 5202 | +17849% |
| pass | 11775 | 11749 | -19% | -43% | 11661 | -26% | -56% | 11377 | -30% | -61% | 16% of 11756 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12916 | 12878 | -19% | -51% | 12743 | -32% | -61% | 12342 | -35% | -65% | 17% of 12886 | +105% |
| yes | 4075 | 4069 | -10% | -2% | 4050 | -23% | -8% | 3985 | -26% | -17% | 23% of 4072 | +22553% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12383 | 12345 | -17% | -49% | 12220 | -30% | -59% | 11851 | -33% | -63% | 17% of 12356 | +104% |
| yes | 4582 | 4576 | -17% | -6% | 4547 | -29% | -26% | 4450 | -32% | -41% | 21% of 4576 | +20101% |
