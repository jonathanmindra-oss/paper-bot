# Coin tracker

Updated 2026-12-24 00:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16479 (each once, at first sight)
- Scam filter: 11476 pass, 5003 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4492 | 4480 | -17% | -6% | 4437 | -29% | -24% | 4355 | -32% | -39% | 21% of 4480 | +20597% |
| soltracker | 11027 | 10991 | -18% | -51% | 10861 | -31% | -60% | 10478 | -33% | -64% | 16% of 10998 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16479 | 16429 | -17% | -41% | 16257 | -30% | -57% | 15793 | -33% | -62% | 18% of 16440 | +5696% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5003 | 4985 | -12% | -36% | 4917 | -38% | -60% | 4749 | -39% | -65% | 23% of 4989 | +18625% |
| pass | 11476 | 11444 | -19% | -43% | 11340 | -26% | -56% | 11044 | -30% | -61% | 16% of 11451 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12461 | 12422 | -19% | -51% | 12283 | -32% | -61% | 11872 | -35% | -65% | 17% of 12430 | +105% |
| yes | 4018 | 4007 | -10% | -1% | 3974 | -22% | -8% | 3921 | -26% | -16% | 23% of 4010 | +22983% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11961 | 11923 | -17% | -48% | 11794 | -30% | -59% | 11412 | -33% | -63% | 17% of 11934 | +105% |
| yes | 4492 | 4480 | -17% | -6% | 4437 | -29% | -24% | 4355 | -32% | -39% | 21% of 4480 | +20597% |
