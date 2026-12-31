# Coin tracker

Updated 2026-12-31 07:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20828 (each once, at first sight)
- Scam filter: 14217 pass, 6611 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5377 | 5373 | -18% | -12% | 5350 | -32% | -42% | 5248 | -35% | -58% | 23% of 5373 | +17803% |
| soltracker | 14547 | 14519 | -19% | -51% | 14442 | -34% | -60% | 14112 | -37% | -64% | 16% of 14526 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20828 | 20792 | -18% | -44% | 20693 | -32% | -58% | 20267 | -36% | -63% | 18% of 20803 | +4675% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6611 | 6596 | -15% | -40% | 6568 | -40% | -60% | 6435 | -43% | -65% | 23% of 6600 | +13967% |
| pass | 14217 | 14196 | -20% | -44% | 14125 | -29% | -56% | 13832 | -32% | -62% | 16% of 14203 | +353% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16209 | 16178 | -20% | -51% | 16096 | -35% | -60% | 15740 | -38% | -65% | 17% of 16186 | +98% |
| yes | 4619 | 4614 | -11% | -2% | 4597 | -24% | -12% | 4527 | -27% | -22% | 25% of 4617 | +20703% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15425 | 15393 | -18% | -48% | 15317 | -33% | -58% | 14993 | -36% | -63% | 17% of 15404 | +98% |
| yes | 5377 | 5373 | -18% | -12% | 5350 | -32% | -42% | 5248 | -35% | -58% | 23% of 5373 | +17803% |
