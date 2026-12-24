# Coin tracker

Updated 2026-12-24 01:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16521 (each once, at first sight)
- Scam filter: 11497 pass, 5024 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4497 | 4492 | -17% | -6% | 4446 | -29% | -25% | 4361 | -32% | -40% | 21% of 4492 | +20555% |
| soltracker | 11064 | 11020 | -18% | -51% | 10885 | -31% | -60% | 10506 | -33% | -64% | 16% of 11027 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16521 | 16468 | -17% | -42% | 16289 | -30% | -57% | 15827 | -33% | -62% | 18% of 16479 | +5685% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5024 | 4999 | -13% | -36% | 4929 | -38% | -60% | 4760 | -39% | -65% | 23% of 5003 | +18580% |
| pass | 11497 | 11469 | -19% | -43% | 11360 | -26% | -56% | 11067 | -30% | -61% | 16% of 11476 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12502 | 12453 | -19% | -51% | 12308 | -32% | -61% | 11902 | -35% | -65% | 17% of 12461 | +105% |
| yes | 4019 | 4015 | -10% | -1% | 3981 | -22% | -8% | 3925 | -26% | -16% | 23% of 4018 | +22943% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11998 | 11950 | -17% | -48% | 11817 | -30% | -59% | 11440 | -33% | -63% | 17% of 11961 | +105% |
| yes | 4497 | 4492 | -17% | -6% | 4446 | -29% | -25% | 4361 | -32% | -40% | 21% of 4492 | +20555% |
