# Coin tracker

Updated 2026-12-31 06:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20817 (each once, at first sight)
- Scam filter: 14210 pass, 6607 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5376 | 5371 | -18% | -12% | 5344 | -32% | -41% | 5243 | -35% | -58% | 23% of 5371 | +17823% |
| soltracker | 14537 | 14508 | -19% | -51% | 14430 | -34% | -60% | 14102 | -37% | -64% | 16% of 14515 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20817 | 20780 | -18% | -44% | 20675 | -32% | -58% | 20252 | -36% | -63% | 19% of 20791 | +4679% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6607 | 6593 | -15% | -41% | 6561 | -40% | -60% | 6426 | -43% | -65% | 23% of 6597 | +13982% |
| pass | 14210 | 14187 | -20% | -44% | 14114 | -29% | -56% | 13826 | -32% | -62% | 16% of 14194 | +353% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16198 | 16166 | -20% | -51% | 16083 | -35% | -60% | 15728 | -38% | -65% | 17% of 16174 | +98% |
| yes | 4619 | 4614 | -11% | -2% | 4592 | -24% | -12% | 4524 | -27% | -21% | 25% of 4617 | +20726% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15415 | 15383 | -18% | -48% | 15305 | -33% | -58% | 14983 | -36% | -63% | 17% of 15394 | +98% |
| yes | 5376 | 5371 | -18% | -12% | 5344 | -32% | -41% | 5243 | -35% | -58% | 23% of 5371 | +17823% |
