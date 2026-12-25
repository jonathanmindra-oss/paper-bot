# Coin tracker

Updated 2026-12-25 03:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17168 (each once, at first sight)
- Scam filter: 11886 pass, 5282 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4620 | 4617 | -17% | -6% | 4586 | -29% | -27% | 4507 | -33% | -42% | 21% of 4617 | +19930% |
| soltracker | 11592 | 11565 | -18% | -51% | 11476 | -31% | -60% | 11094 | -34% | -64% | 16% of 11572 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17168 | 17134 | -17% | -42% | 17015 | -30% | -57% | 16557 | -33% | -62% | 18% of 17145 | +5447% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5282 | 5270 | -13% | -38% | 5227 | -39% | -61% | 5035 | -40% | -65% | 23% of 5274 | +17527% |
| pass | 11886 | 11864 | -19% | -44% | 11788 | -27% | -56% | 11522 | -30% | -61% | 16% of 11871 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13067 | 13039 | -19% | -51% | 12939 | -33% | -61% | 12535 | -35% | -65% | 17% of 13047 | +104% |
| yes | 4101 | 4095 | -11% | -2% | 4076 | -23% | -8% | 4022 | -26% | -17% | 23% of 4098 | +22410% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12522 | 12491 | -17% | -49% | 12403 | -31% | -59% | 12024 | -33% | -63% | 17% of 12502 | +104% |
| yes | 4620 | 4617 | -17% | -6% | 4586 | -29% | -27% | 4507 | -33% | -42% | 21% of 4617 | +19930% |
