# Coin tracker

Updated 2026-12-25 14:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17407 (each once, at first sight)
- Scam filter: 12031 pass, 5376 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4660 | 4653 | -17% | -6% | 4638 | -29% | -29% | 4547 | -33% | -43% | 21% of 4653 | +19708% |
| soltracker | 11791 | 11766 | -18% | -51% | 11680 | -32% | -60% | 11294 | -34% | -64% | 16% of 11773 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17407 | 17371 | -17% | -43% | 17270 | -30% | -57% | 16794 | -33% | -62% | 18% of 17382 | +5368% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5376 | 5361 | -13% | -38% | 5327 | -39% | -60% | 5133 | -40% | -65% | 23% of 5365 | +17201% |
| pass | 12031 | 12010 | -19% | -44% | 11943 | -27% | -56% | 11661 | -30% | -61% | 16% of 12017 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13275 | 13247 | -19% | -51% | 13155 | -33% | -61% | 12744 | -35% | -65% | 17% of 13255 | +104% |
| yes | 4132 | 4124 | -10% | -2% | 4115 | -23% | -9% | 4050 | -27% | -17% | 23% of 4127 | +22199% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12721 | 12692 | -17% | -49% | 12606 | -31% | -59% | 12221 | -33% | -63% | 17% of 12703 | +104% |
| yes | 4660 | 4653 | -17% | -6% | 4638 | -29% | -29% | 4547 | -33% | -43% | 21% of 4653 | +19708% |
