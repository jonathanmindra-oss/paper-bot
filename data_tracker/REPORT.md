# Coin tracker

Updated 2026-12-28 10:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19052 (each once, at first sight)
- Scam filter: 13073 pass, 5979 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4987 | 4984 | -18% | -9% | 4965 | -30% | -34% | 4877 | -35% | -50% | 22% of 4984 | +18415% |
| soltracker | 13138 | 13117 | -19% | -51% | 13037 | -33% | -60% | 12661 | -36% | -64% | 16% of 13124 | +104% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19052 | 19024 | -18% | -44% | 18925 | -32% | -58% | 18469 | -35% | -63% | 18% of 19035 | +4904% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5979 | 5970 | -14% | -40% | 5930 | -40% | -61% | 5749 | -42% | -65% | 23% of 5974 | +15459% |
| pass | 13073 | 13054 | -20% | -44% | 12995 | -28% | -56% | 12720 | -32% | -61% | 16% of 13061 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14704 | 14681 | -20% | -51% | 14598 | -34% | -61% | 14202 | -37% | -65% | 17% of 14689 | +100% |
| yes | 4348 | 4343 | -10% | -2% | 4327 | -23% | -10% | 4267 | -28% | -19% | 24% of 4346 | +21116% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14039 | 14014 | -18% | -49% | 13934 | -32% | -59% | 13566 | -35% | -63% | 17% of 14025 | +100% |
| yes | 4987 | 4984 | -18% | -9% | 4965 | -30% | -34% | 4877 | -35% | -50% | 22% of 4984 | +18415% |
