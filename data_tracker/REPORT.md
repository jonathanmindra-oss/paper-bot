# Coin tracker

Updated 2026-12-25 08:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17279 (each once, at first sight)
- Scam filter: 11948 pass, 5331 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4638 | 4636 | -17% | -6% | 4618 | -30% | -29% | 4523 | -33% | -42% | 21% of 4636 | +19792% |
| soltracker | 11685 | 11659 | -18% | -51% | 11567 | -32% | -60% | 11198 | -34% | -64% | 16% of 11666 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17279 | 17247 | -17% | -43% | 17137 | -30% | -57% | 16676 | -33% | -62% | 18% of 17258 | +5408% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5331 | 5320 | -13% | -38% | 5270 | -39% | -61% | 5086 | -40% | -65% | 23% of 5324 | +17385% |
| pass | 11948 | 11927 | -19% | -44% | 11867 | -27% | -56% | 11590 | -30% | -61% | 16% of 11934 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13161 | 13133 | -19% | -51% | 13041 | -33% | -61% | 12643 | -35% | -65% | 17% of 13141 | +104% |
| yes | 4118 | 4114 | -10% | -2% | 4096 | -23% | -8% | 4033 | -26% | -17% | 23% of 4117 | +22301% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12615 | 12585 | -17% | -49% | 12493 | -31% | -59% | 12127 | -33% | -63% | 17% of 12596 | +104% |
| yes | 4638 | 4636 | -17% | -6% | 4618 | -30% | -29% | 4523 | -33% | -42% | 21% of 4636 | +19792% |
