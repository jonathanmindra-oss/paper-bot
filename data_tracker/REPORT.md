# Coin tracker

Updated 2026-12-25 06:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17233 (each once, at first sight)
- Scam filter: 11917 pass, 5316 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4632 | 4629 | -17% | -6% | 4609 | -30% | -28% | 4517 | -33% | -42% | 21% of 4629 | +19831% |
| soltracker | 11645 | 11629 | -18% | -51% | 11537 | -31% | -60% | 11171 | -34% | -64% | 16% of 11636 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17233 | 17210 | -17% | -43% | 17098 | -30% | -57% | 16644 | -33% | -62% | 18% of 17221 | +5421% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5316 | 5307 | -13% | -38% | 5253 | -39% | -61% | 5073 | -40% | -65% | 23% of 5311 | +17441% |
| pass | 11917 | 11903 | -19% | -44% | 11845 | -27% | -56% | 11571 | -30% | -61% | 16% of 11910 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13119 | 13102 | -19% | -51% | 13010 | -33% | -61% | 12614 | -35% | -65% | 17% of 13110 | +104% |
| yes | 4114 | 4108 | -10% | -2% | 4088 | -23% | -8% | 4030 | -26% | -17% | 23% of 4111 | +22344% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12575 | 12555 | -17% | -49% | 12463 | -31% | -59% | 12101 | -33% | -63% | 17% of 12566 | +104% |
| yes | 4632 | 4629 | -17% | -6% | 4609 | -30% | -28% | 4517 | -33% | -42% | 21% of 4629 | +19831% |
