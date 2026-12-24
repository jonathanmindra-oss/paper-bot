# Coin tracker

Updated 2026-12-24 06:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16651 (each once, at first sight)
- Scam filter: 11575 pass, 5076 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4516 | 4514 | -17% | -6% | 4492 | -29% | -25% | 4383 | -33% | -40% | 21% of 4514 | +20345% |
| soltracker | 11175 | 11153 | -18% | -51% | 11022 | -31% | -60% | 10608 | -34% | -64% | 16% of 11160 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16651 | 16623 | -17% | -42% | 16470 | -30% | -57% | 15950 | -33% | -62% | 18% of 16634 | +5624% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5076 | 5063 | -13% | -37% | 4999 | -38% | -60% | 4799 | -39% | -65% | 23% of 5067 | +18321% |
| pass | 11575 | 11560 | -19% | -43% | 11471 | -26% | -56% | 11151 | -30% | -61% | 16% of 11567 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12619 | 12595 | -19% | -51% | 12455 | -32% | -61% | 12010 | -35% | -65% | 17% of 12603 | +105% |
| yes | 4032 | 4028 | -10% | -1% | 4015 | -23% | -8% | 3940 | -26% | -16% | 23% of 4031 | +22749% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12109 | 12083 | -17% | -48% | 11952 | -30% | -59% | 11541 | -33% | -63% | 17% of 12094 | +104% |
| yes | 4516 | 4514 | -17% | -6% | 4492 | -29% | -25% | 4383 | -33% | -40% | 21% of 4514 | +20345% |
