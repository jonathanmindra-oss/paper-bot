# Coin tracker

Updated 2026-12-23 10:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16037 (each once, at first sight)
- Scam filter: 11208 pass, 4829 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4397 | 4395 | -17% | -5% | 4379 | -29% | -24% | 4257 | -32% | -36% | 21% of 4395 | +20867% |
| soltracker | 10677 | 10656 | -18% | -51% | 10583 | -30% | -60% | 10143 | -33% | -64% | 16% of 10663 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16037 | 16010 | -17% | -41% | 15922 | -29% | -57% | 15367 | -33% | -62% | 18% of 16021 | +5814% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4829 | 4816 | -13% | -36% | 4795 | -38% | -60% | 4590 | -39% | -65% | 23% of 4820 | +19096% |
| pass | 11208 | 11194 | -19% | -42% | 11127 | -26% | -55% | 10777 | -30% | -61% | 16% of 11201 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12087 | 12065 | -19% | -51% | 11984 | -32% | -61% | 11519 | -35% | -65% | 17% of 12073 | +105% |
| yes | 3950 | 3945 | -10% | -1% | 3938 | -23% | -8% | 3848 | -26% | -15% | 23% of 3948 | +23192% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11614 | 11589 | -17% | -48% | 11517 | -30% | -59% | 11084 | -33% | -63% | 17% of 11600 | +105% |
| yes | 4397 | 4395 | -17% | -5% | 4379 | -29% | -24% | 4257 | -32% | -36% | 21% of 4395 | +20867% |
