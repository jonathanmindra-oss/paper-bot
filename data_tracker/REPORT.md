# Coin tracker

Updated 2026-12-25 08:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17270 (each once, at first sight)
- Scam filter: 11942 pass, 5328 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4637 | 4634 | -17% | -6% | 4617 | -30% | -29% | 4523 | -33% | -42% | 21% of 4634 | +19797% |
| soltracker | 11677 | 11647 | -18% | -51% | 11567 | -32% | -60% | 11198 | -34% | -64% | 16% of 11654 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17270 | 17233 | -17% | -43% | 17136 | -30% | -57% | 16676 | -33% | -62% | 18% of 17244 | +5409% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5328 | 5317 | -13% | -38% | 5270 | -39% | -61% | 5086 | -40% | -65% | 23% of 5321 | +17385% |
| pass | 11942 | 11916 | -19% | -44% | 11866 | -27% | -56% | 11590 | -30% | -61% | 16% of 11923 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13152 | 13121 | -19% | -51% | 13041 | -33% | -61% | 12643 | -35% | -65% | 17% of 13129 | +104% |
| yes | 4118 | 4112 | -10% | -2% | 4095 | -23% | -8% | 4033 | -26% | -17% | 23% of 4115 | +22306% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12607 | 12573 | -17% | -49% | 12493 | -31% | -59% | 12127 | -33% | -63% | 17% of 12584 | +104% |
| yes | 4637 | 4634 | -17% | -6% | 4617 | -30% | -29% | 4523 | -33% | -42% | 21% of 4634 | +19797% |
