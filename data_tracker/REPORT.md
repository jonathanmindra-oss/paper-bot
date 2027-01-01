# Coin tracker

Updated 2027-01-01 01:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21211 (each once, at first sight)
- Scam filter: 14481 pass, 6730 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5483 | 5479 | -19% | -13% | 5439 | -32% | -43% | 5348 | -35% | -60% | 24% of 5479 | +17513% |
| soltracker | 14828 | 14811 | -19% | -50% | 14736 | -33% | -59% | 14443 | -37% | -64% | 15% of 14818 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21211 | 21186 | -19% | -44% | 21072 | -32% | -58% | 20692 | -36% | -63% | 19% of 21197 | +4593% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6730 | 6723 | -15% | -41% | 6693 | -40% | -60% | 6569 | -43% | -65% | 23% of 6727 | +13708% |
| pass | 14481 | 14463 | -20% | -44% | 14379 | -28% | -56% | 14123 | -33% | -62% | 17% of 14470 | +349% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16512 | 16493 | -21% | -51% | 16411 | -34% | -60% | 16096 | -38% | -65% | 17% of 16501 | +98% |
| yes | 4699 | 4693 | -12% | -2% | 4661 | -24% | -13% | 4596 | -28% | -23% | 25% of 4696 | +20420% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15702 | 15681 | -18% | -48% | 15607 | -32% | -58% | 15318 | -36% | -63% | 17% of 15692 | +99% |
| yes | 5483 | 5479 | -19% | -13% | 5439 | -32% | -43% | 5348 | -35% | -60% | 24% of 5479 | +17513% |
