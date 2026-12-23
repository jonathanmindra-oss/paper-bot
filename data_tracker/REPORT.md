# Coin tracker

Updated 2026-12-23 18:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16281 (each once, at first sight)
- Scam filter: 11353 pass, 4928 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4441 | 4436 | -17% | -5% | 4408 | -29% | -24% | 4297 | -32% | -37% | 21% of 4436 | +20731% |
| soltracker | 10877 | 10840 | -17% | -51% | 10717 | -31% | -60% | 10344 | -33% | -64% | 16% of 10847 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16281 | 16235 | -17% | -41% | 16084 | -30% | -57% | 15605 | -33% | -62% | 18% of 16246 | +5756% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4928 | 4908 | -12% | -36% | 4843 | -38% | -60% | 4674 | -39% | -65% | 23% of 4912 | +18908% |
| pass | 11353 | 11327 | -18% | -43% | 11241 | -26% | -55% | 10931 | -30% | -61% | 16% of 11334 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12300 | 12262 | -19% | -51% | 12132 | -32% | -61% | 11731 | -35% | -65% | 17% of 12270 | +105% |
| yes | 3981 | 3973 | -10% | -1% | 3952 | -23% | -8% | 3874 | -25% | -15% | 23% of 3976 | +23110% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11814 | 11773 | -16% | -48% | 11650 | -30% | -59% | 11282 | -33% | -63% | 17% of 11784 | +105% |
| yes | 4441 | 4436 | -17% | -5% | 4408 | -29% | -24% | 4297 | -32% | -37% | 21% of 4436 | +20731% |
