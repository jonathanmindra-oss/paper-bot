# Coin tracker

Updated 2026-12-28 02:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18885 (each once, at first sight)
- Scam filter: 12969 pass, 5916 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4952 | 4950 | -18% | -9% | 4924 | -30% | -33% | 4845 | -35% | -49% | 22% of 4950 | +18567% |
| soltracker | 13004 | 12979 | -19% | -51% | 12861 | -33% | -60% | 12539 | -36% | -64% | 16% of 12986 | +104% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18885 | 18854 | -18% | -44% | 18712 | -32% | -58% | 18319 | -35% | -63% | 18% of 18865 | +4960% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5916 | 5906 | -14% | -40% | 5849 | -40% | -61% | 5696 | -42% | -65% | 23% of 5910 | +15673% |
| pass | 12969 | 12948 | -20% | -44% | 12863 | -28% | -56% | 12623 | -32% | -61% | 16% of 12955 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14564 | 14538 | -20% | -51% | 14417 | -34% | -61% | 14069 | -37% | -65% | 17% of 14546 | +101% |
| yes | 4321 | 4316 | -10% | -2% | 4295 | -23% | -10% | 4250 | -28% | -19% | 24% of 4319 | +21272% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13907 | 13878 | -18% | -49% | 13762 | -32% | -59% | 13448 | -35% | -63% | 17% of 13889 | +101% |
| yes | 4952 | 4950 | -18% | -9% | 4924 | -30% | -33% | 4845 | -35% | -49% | 22% of 4950 | +18567% |
