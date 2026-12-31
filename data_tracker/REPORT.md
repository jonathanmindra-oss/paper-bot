# Coin tracker

Updated 2026-12-31 05:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20778 (each once, at first sight)
- Scam filter: 14186 pass, 6592 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5368 | 5362 | -18% | -12% | 5335 | -32% | -41% | 5240 | -35% | -58% | 23% of 5362 | +17853% |
| soltracker | 14505 | 14486 | -19% | -51% | 14399 | -34% | -60% | 14066 | -37% | -64% | 16% of 14493 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20778 | 20749 | -18% | -44% | 20635 | -32% | -58% | 20214 | -36% | -63% | 19% of 20760 | +4688% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6592 | 6584 | -15% | -40% | 6558 | -40% | -60% | 6412 | -43% | -65% | 23% of 6588 | +13988% |
| pass | 14186 | 14165 | -20% | -44% | 14077 | -29% | -56% | 13802 | -32% | -62% | 16% of 14172 | +354% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16162 | 16141 | -20% | -51% | 16051 | -35% | -60% | 15693 | -38% | -65% | 17% of 16149 | +98% |
| yes | 4616 | 4608 | -11% | -2% | 4584 | -24% | -12% | 4521 | -27% | -21% | 25% of 4611 | +20762% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15384 | 15361 | -18% | -48% | 15274 | -33% | -58% | 14948 | -36% | -63% | 17% of 15372 | +98% |
| yes | 5368 | 5362 | -18% | -12% | 5335 | -32% | -41% | 5240 | -35% | -58% | 23% of 5362 | +17853% |
