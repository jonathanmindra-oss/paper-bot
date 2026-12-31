# Coin tracker

Updated 2026-12-31 05:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20791 (each once, at first sight)
- Scam filter: 14194 pass, 6597 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5371 | 5366 | -18% | -12% | 5337 | -32% | -41% | 5242 | -35% | -58% | 23% of 5366 | +17846% |
| soltracker | 14515 | 14494 | -19% | -51% | 14410 | -34% | -60% | 14080 | -37% | -64% | 16% of 14501 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20791 | 20761 | -18% | -44% | 20648 | -32% | -58% | 20229 | -36% | -63% | 19% of 20772 | +4685% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6597 | 6587 | -15% | -41% | 6560 | -40% | -60% | 6417 | -43% | -65% | 23% of 6591 | +13984% |
| pass | 14194 | 14174 | -20% | -44% | 14088 | -29% | -56% | 13812 | -32% | -62% | 16% of 14181 | +354% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16174 | 16149 | -20% | -51% | 16062 | -35% | -60% | 15707 | -38% | -65% | 17% of 16157 | +98% |
| yes | 4617 | 4612 | -11% | -2% | 4586 | -24% | -12% | 4522 | -27% | -21% | 25% of 4615 | +20753% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15394 | 15369 | -18% | -48% | 15285 | -33% | -58% | 14961 | -36% | -63% | 17% of 15380 | +98% |
| yes | 5371 | 5366 | -18% | -12% | 5337 | -32% | -41% | 5242 | -35% | -58% | 23% of 5366 | +17846% |
