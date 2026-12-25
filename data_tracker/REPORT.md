# Coin tracker

Updated 2026-12-25 01:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17130 (each once, at first sight)
- Scam filter: 11864 pass, 5266 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4613 | 4608 | -17% | -6% | 4578 | -29% | -27% | 4497 | -33% | -42% | 21% of 4608 | +19965% |
| soltracker | 11561 | 11535 | -18% | -51% | 11424 | -31% | -60% | 11060 | -34% | -64% | 16% of 11542 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17130 | 17095 | -17% | -42% | 16955 | -30% | -57% | 16513 | -33% | -62% | 18% of 17106 | +5466% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5266 | 5253 | -13% | -38% | 5199 | -39% | -60% | 5021 | -40% | -65% | 23% of 5257 | +17620% |
| pass | 11864 | 11842 | -19% | -44% | 11756 | -26% | -56% | 11492 | -30% | -61% | 16% of 11849 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13035 | 13007 | -19% | -51% | 12884 | -33% | -61% | 12497 | -35% | -65% | 17% of 13015 | +104% |
| yes | 4095 | 4088 | -10% | -2% | 4071 | -23% | -8% | 4016 | -26% | -17% | 23% of 4091 | +22437% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12491 | 12461 | -17% | -49% | 12351 | -30% | -59% | 11990 | -33% | -63% | 17% of 12472 | +104% |
| yes | 4613 | 4608 | -17% | -6% | 4578 | -29% | -27% | 4497 | -33% | -42% | 21% of 4608 | +19965% |
