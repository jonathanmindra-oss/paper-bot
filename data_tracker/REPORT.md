# Coin tracker

Updated 2026-12-25 03:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17182 (each once, at first sight)
- Scam filter: 11890 pass, 5292 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4621 | 4619 | -17% | -6% | 4590 | -30% | -28% | 4508 | -33% | -42% | 21% of 4619 | +19913% |
| soltracker | 11605 | 11576 | -18% | -51% | 11476 | -31% | -60% | 11109 | -34% | -64% | 16% of 11583 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17182 | 17147 | -17% | -42% | 17019 | -30% | -57% | 16573 | -33% | -62% | 18% of 17158 | +5445% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5292 | 5276 | -13% | -38% | 5227 | -39% | -61% | 5042 | -40% | -65% | 23% of 5280 | +17527% |
| pass | 11890 | 11871 | -19% | -44% | 11792 | -27% | -56% | 11531 | -30% | -61% | 16% of 11878 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13080 | 13050 | -19% | -51% | 12942 | -33% | -61% | 12550 | -35% | -65% | 17% of 13058 | +104% |
| yes | 4102 | 4097 | -11% | -2% | 4077 | -23% | -8% | 4023 | -26% | -17% | 23% of 4100 | +22404% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12535 | 12502 | -17% | -49% | 12403 | -31% | -59% | 12039 | -33% | -63% | 17% of 12513 | +104% |
| yes | 4621 | 4619 | -17% | -6% | 4590 | -30% | -28% | 4508 | -33% | -42% | 21% of 4619 | +19913% |
