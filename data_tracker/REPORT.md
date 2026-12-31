# Coin tracker

Updated 2026-12-31 05:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20779 (each once, at first sight)
- Scam filter: 14187 pass, 6592 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5369 | 5364 | -18% | -12% | 5336 | -32% | -41% | 5241 | -35% | -58% | 23% of 5364 | +17850% |
| soltracker | 14505 | 14494 | -19% | -51% | 14399 | -34% | -60% | 14066 | -37% | -64% | 16% of 14501 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20779 | 20759 | -18% | -44% | 20636 | -32% | -58% | 20215 | -36% | -63% | 18% of 20770 | +4688% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6592 | 6586 | -15% | -41% | 6558 | -40% | -60% | 6413 | -43% | -65% | 23% of 6590 | +13988% |
| pass | 14187 | 14173 | -20% | -44% | 14078 | -29% | -56% | 13802 | -32% | -62% | 16% of 14180 | +354% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16162 | 16148 | -20% | -51% | 16051 | -35% | -60% | 15693 | -38% | -65% | 17% of 16156 | +98% |
| yes | 4617 | 4611 | -11% | -2% | 4585 | -24% | -12% | 4522 | -27% | -21% | 25% of 4614 | +20757% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15384 | 15369 | -18% | -48% | 15274 | -33% | -58% | 14948 | -36% | -63% | 17% of 15380 | +98% |
| yes | 5369 | 5364 | -18% | -12% | 5336 | -32% | -41% | 5241 | -35% | -58% | 23% of 5364 | +17850% |
