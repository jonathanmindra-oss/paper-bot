# Coin tracker

Updated 2026-12-25 09:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17301 (each once, at first sight)
- Scam filter: 11959 pass, 5342 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4638 | 4638 | -17% | -6% | 4620 | -30% | -29% | 4525 | -33% | -43% | 21% of 4638 | +19784% |
| soltracker | 11707 | 11678 | -18% | -51% | 11587 | -31% | -60% | 11217 | -34% | -64% | 16% of 11685 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17301 | 17268 | -17% | -43% | 17159 | -30% | -57% | 16696 | -33% | -62% | 18% of 17279 | +5402% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5342 | 5327 | -13% | -38% | 5278 | -39% | -61% | 5092 | -40% | -65% | 23% of 5331 | +17359% |
| pass | 11959 | 11941 | -19% | -44% | 11881 | -27% | -56% | 11604 | -30% | -61% | 16% of 11948 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13183 | 13153 | -19% | -51% | 13061 | -33% | -61% | 12662 | -35% | -65% | 17% of 13161 | +104% |
| yes | 4118 | 4115 | -10% | -2% | 4098 | -23% | -8% | 4034 | -26% | -17% | 23% of 4118 | +22290% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12637 | 12604 | -17% | -49% | 12513 | -31% | -59% | 12145 | -33% | -63% | 17% of 12615 | +104% |
| yes | 4638 | 4638 | -17% | -6% | 4620 | -30% | -29% | 4525 | -33% | -43% | 21% of 4638 | +19784% |
