# Coin tracker

Updated 2026-12-24 06:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16648 (each once, at first sight)
- Scam filter: 11575 pass, 5073 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4516 | 4512 | -17% | -6% | 4488 | -29% | -25% | 4383 | -33% | -40% | 21% of 4512 | +20364% |
| soltracker | 11172 | 11148 | -18% | -51% | 11022 | -31% | -60% | 10600 | -34% | -64% | 16% of 11155 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16648 | 16616 | -17% | -42% | 16466 | -30% | -57% | 15942 | -33% | -62% | 18% of 16627 | +5625% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5073 | 5060 | -13% | -37% | 4999 | -38% | -60% | 4799 | -39% | -65% | 23% of 5064 | +18321% |
| pass | 11575 | 11556 | -19% | -43% | 11467 | -26% | -56% | 11143 | -30% | -61% | 16% of 11563 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12616 | 12589 | -19% | -51% | 12455 | -32% | -61% | 12002 | -35% | -65% | 17% of 12597 | +105% |
| yes | 4032 | 4027 | -10% | -1% | 4011 | -23% | -8% | 3940 | -26% | -16% | 23% of 4030 | +22772% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12106 | 12078 | -17% | -48% | 11952 | -30% | -59% | 11533 | -33% | -63% | 17% of 12089 | +104% |
| yes | 4516 | 4512 | -17% | -6% | 4488 | -29% | -25% | 4383 | -33% | -40% | 21% of 4512 | +20364% |
