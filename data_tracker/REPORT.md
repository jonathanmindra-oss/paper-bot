# Coin tracker

Updated 2026-12-24 20:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16991 (each once, at first sight)
- Scam filter: 11775 pass, 5216 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4582 | 4573 | -17% | -6% | 4544 | -29% | -26% | 4448 | -33% | -41% | 21% of 4573 | +20114% |
| soltracker | 11452 | 11418 | -18% | -51% | 11285 | -31% | -60% | 10902 | -34% | -64% | 16% of 11425 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16991 | 16944 | -17% | -42% | 16782 | -30% | -57% | 16308 | -33% | -62% | 18% of 16955 | +5521% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5216 | 5198 | -13% | -38% | 5130 | -38% | -60% | 4940 | -40% | -65% | 23% of 5202 | +17856% |
| pass | 11775 | 11746 | -19% | -43% | 11652 | -26% | -56% | 11368 | -30% | -61% | 16% of 11753 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12916 | 12877 | -19% | -51% | 12735 | -32% | -61% | 12325 | -35% | -65% | 17% of 12885 | +105% |
| yes | 4075 | 4067 | -10% | -2% | 4047 | -23% | -8% | 3983 | -26% | -17% | 23% of 4070 | +22570% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12383 | 12345 | -17% | -49% | 12212 | -30% | -59% | 11834 | -33% | -63% | 17% of 12356 | +104% |
| yes | 4582 | 4573 | -17% | -6% | 4544 | -29% | -26% | 4448 | -33% | -41% | 21% of 4573 | +20114% |
