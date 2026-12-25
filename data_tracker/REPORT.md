# Coin tracker

Updated 2026-12-25 10:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17316 (each once, at first sight)
- Scam filter: 11971 pass, 5345 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4642 | 4638 | -17% | -6% | 4625 | -30% | -29% | 4526 | -33% | -43% | 21% of 4638 | +19763% |
| soltracker | 11718 | 11689 | -18% | -51% | 11606 | -31% | -60% | 11234 | -34% | -64% | 16% of 11696 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17316 | 17279 | -17% | -43% | 17183 | -30% | -57% | 16714 | -33% | -62% | 18% of 17290 | +5394% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5345 | 5334 | -13% | -38% | 5291 | -39% | -61% | 5102 | -40% | -65% | 23% of 5338 | +17317% |
| pass | 11971 | 11945 | -19% | -44% | 11892 | -27% | -56% | 11612 | -30% | -61% | 16% of 11952 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13196 | 13164 | -19% | -51% | 13080 | -33% | -61% | 12679 | -35% | -65% | 17% of 13172 | +104% |
| yes | 4120 | 4115 | -10% | -2% | 4103 | -23% | -8% | 4035 | -26% | -17% | 23% of 4118 | +22263% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12648 | 12615 | -17% | -49% | 12532 | -31% | -59% | 12162 | -33% | -63% | 17% of 12626 | +104% |
| yes | 4642 | 4638 | -17% | -6% | 4625 | -30% | -29% | 4526 | -33% | -43% | 21% of 4638 | +19763% |
