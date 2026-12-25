# Coin tracker

Updated 2026-12-25 06:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17233 (each once, at first sight)
- Scam filter: 11917 pass, 5316 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4632 | 4629 | -17% | -6% | 4608 | -30% | -28% | 4516 | -33% | -42% | 21% of 4629 | +19835% |
| soltracker | 11645 | 11623 | -18% | -51% | 11537 | -31% | -60% | 11171 | -34% | -64% | 16% of 11630 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17233 | 17204 | -17% | -42% | 17097 | -30% | -57% | 16643 | -33% | -62% | 18% of 17215 | +5421% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5316 | 5305 | -13% | -38% | 5253 | -39% | -61% | 5073 | -40% | -65% | 23% of 5309 | +17441% |
| pass | 11917 | 11899 | -19% | -44% | 11844 | -27% | -56% | 11570 | -30% | -61% | 16% of 11906 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13119 | 13097 | -19% | -51% | 13009 | -33% | -61% | 12614 | -35% | -65% | 17% of 13105 | +104% |
| yes | 4114 | 4107 | -10% | -2% | 4088 | -23% | -8% | 4029 | -26% | -17% | 23% of 4110 | +22344% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12575 | 12549 | -17% | -49% | 12463 | -31% | -59% | 12101 | -33% | -63% | 17% of 12560 | +104% |
| yes | 4632 | 4629 | -17% | -6% | 4608 | -30% | -28% | 4516 | -33% | -42% | 21% of 4629 | +19835% |
