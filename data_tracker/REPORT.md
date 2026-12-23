# Coin tracker

Updated 2026-12-23 23:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16440 (each once, at first sight)
- Scam filter: 11451 pass, 4989 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4480 | 4469 | -17% | -6% | 4433 | -29% | -24% | 4343 | -32% | -39% | 21% of 4469 | +20615% |
| soltracker | 10998 | 10976 | -18% | -51% | 10824 | -31% | -60% | 10444 | -33% | -64% | 16% of 10983 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16440 | 16403 | -17% | -41% | 16216 | -30% | -57% | 15748 | -33% | -62% | 18% of 16414 | +5711% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4989 | 4982 | -12% | -36% | 4898 | -38% | -60% | 4729 | -39% | -65% | 23% of 4986 | +18697% |
| pass | 11451 | 11421 | -19% | -43% | 11318 | -26% | -56% | 11019 | -30% | -61% | 16% of 11428 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12430 | 12404 | -19% | -51% | 12245 | -32% | -61% | 11837 | -35% | -65% | 17% of 12412 | +105% |
| yes | 4010 | 3999 | -10% | -1% | 3971 | -22% | -8% | 3911 | -26% | -16% | 23% of 4002 | +23000% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11934 | 11908 | -17% | -48% | 11757 | -30% | -59% | 11379 | -33% | -63% | 17% of 11919 | +105% |
| yes | 4480 | 4469 | -17% | -6% | 4433 | -29% | -24% | 4343 | -32% | -39% | 21% of 4469 | +20615% |
