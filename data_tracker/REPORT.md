# Coin tracker

Updated 2026-12-26 11:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17909 (each once, at first sight)
- Scam filter: 12351 pass, 5558 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4765 | 4762 | -17% | -7% | 4746 | -30% | -31% | 4644 | -34% | -44% | 22% of 4762 | +19261% |
| soltracker | 12197 | 12181 | -18% | -51% | 12078 | -32% | -60% | 11732 | -35% | -64% | 16% of 12188 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17909 | 17886 | -17% | -43% | 17769 | -31% | -57% | 17328 | -34% | -62% | 18% of 17897 | +5219% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5558 | 5553 | -13% | -38% | 5506 | -39% | -61% | 5346 | -40% | -65% | 23% of 5557 | +16644% |
| pass | 12351 | 12333 | -19% | -44% | 12263 | -27% | -56% | 11982 | -31% | -61% | 16% of 12340 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13703 | 13686 | -20% | -51% | 13580 | -33% | -61% | 13209 | -36% | -65% | 17% of 13694 | +103% |
| yes | 4206 | 4200 | -10% | -2% | 4189 | -23% | -9% | 4119 | -27% | -18% | 23% of 4203 | +21808% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13118 | 13098 | -17% | -49% | 12997 | -31% | -59% | 12658 | -34% | -63% | 17% of 13109 | +103% |
| yes | 4765 | 4762 | -17% | -7% | 4746 | -30% | -31% | 4644 | -34% | -44% | 22% of 4762 | +19261% |
