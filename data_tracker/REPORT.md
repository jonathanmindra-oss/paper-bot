# Coin tracker

Updated 2026-12-22 02:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15214 (each once, at first sight)
- Scam filter: 10675 pass, 4539 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4228 | 4222 | -17% | -5% | 4182 | -28% | -19% | 4104 | -31% | -32% | 20% of 4222 | +21845% |
| soltracker | 10013 | 9977 | -18% | -51% | 9839 | -30% | -60% | 9496 | -33% | -64% | 16% of 9984 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15214 | 15170 | -17% | -40% | 14996 | -29% | -56% | 14583 | -32% | -62% | 18% of 15181 | +6166% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4539 | 4518 | -12% | -32% | 4462 | -37% | -60% | 4326 | -38% | -65% | 23% of 4522 | +20512% |
| pass | 10675 | 10652 | -19% | -41% | 10534 | -26% | -55% | 10257 | -29% | -60% | 16% of 10659 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11382 | 11344 | -19% | -51% | 11199 | -32% | -61% | 10832 | -34% | -65% | 17% of 11352 | +104% |
| yes | 3832 | 3826 | -10% | -1% | 3797 | -22% | -7% | 3751 | -26% | -14% | 23% of 3829 | +24049% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10960 | 10922 | -17% | -48% | 10788 | -30% | -59% | 10453 | -32% | -63% | 18% of 10933 | +104% |
| yes | 4228 | 4222 | -17% | -5% | 4182 | -28% | -19% | 4104 | -31% | -32% | 20% of 4222 | +21845% |
