# Coin tracker

Updated 2026-12-23 23:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16454 (each once, at first sight)
- Scam filter: 11461 pass, 4993 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4482 | 4470 | -17% | -6% | 4433 | -29% | -24% | 4348 | -32% | -39% | 21% of 4470 | +20615% |
| soltracker | 11011 | 10976 | -18% | -51% | 10842 | -31% | -60% | 10460 | -33% | -64% | 16% of 10983 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16454 | 16404 | -17% | -41% | 16234 | -30% | -57% | 15769 | -33% | -62% | 18% of 16415 | +5704% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4993 | 4982 | -12% | -36% | 4908 | -38% | -60% | 4738 | -39% | -65% | 23% of 4986 | +18659% |
| pass | 11461 | 11422 | -19% | -43% | 11326 | -26% | -56% | 11031 | -30% | -61% | 16% of 11429 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12443 | 12404 | -19% | -51% | 12263 | -32% | -61% | 11853 | -35% | -65% | 17% of 12412 | +105% |
| yes | 4011 | 4000 | -10% | -1% | 3971 | -22% | -8% | 3916 | -26% | -16% | 23% of 4003 | +23000% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11946 | 11908 | -17% | -48% | 11775 | -30% | -59% | 11395 | -33% | -63% | 17% of 11919 | +105% |
| yes | 4482 | 4470 | -17% | -6% | 4433 | -29% | -24% | 4348 | -32% | -39% | 21% of 4470 | +20615% |
