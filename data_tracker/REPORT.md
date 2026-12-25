# Coin tracker

Updated 2026-12-25 11:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17348 (each once, at first sight)
- Scam filter: 11994 pass, 5354 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4646 | 4642 | -17% | -6% | 4629 | -30% | -29% | 4531 | -33% | -42% | 21% of 4642 | +19746% |
| soltracker | 11746 | 11719 | -18% | -51% | 11631 | -31% | -60% | 11252 | -34% | -64% | 16% of 11726 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17348 | 17313 | -17% | -43% | 17212 | -30% | -57% | 16737 | -33% | -62% | 18% of 17324 | +5385% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5354 | 5344 | -13% | -38% | 5307 | -39% | -60% | 5112 | -40% | -65% | 23% of 5348 | +17265% |
| pass | 11994 | 11969 | -19% | -44% | 11905 | -27% | -56% | 11625 | -30% | -61% | 16% of 11976 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13225 | 13196 | -19% | -51% | 13104 | -33% | -61% | 12698 | -35% | -65% | 17% of 13204 | +104% |
| yes | 4123 | 4117 | -10% | -2% | 4108 | -23% | -9% | 4039 | -26% | -17% | 23% of 4120 | +22236% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12676 | 12645 | -17% | -49% | 12557 | -31% | -59% | 12180 | -33% | -63% | 17% of 12656 | +104% |
| yes | 4646 | 4642 | -17% | -6% | 4629 | -30% | -29% | 4531 | -33% | -42% | 21% of 4642 | +19746% |
