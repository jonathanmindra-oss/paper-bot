# Coin tracker

Updated 2026-12-22 19:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15642 (each once, at first sight)
- Scam filter: 10955 pass, 4687 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4301 | 4297 | -17% | -5% | 4271 | -28% | -21% | 4174 | -32% | -34% | 20% of 4297 | +21392% |
| soltracker | 10373 | 10341 | -18% | -51% | 10198 | -30% | -60% | 9824 | -33% | -64% | 15% of 10348 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15642 | 15602 | -17% | -41% | 15434 | -29% | -56% | 14973 | -32% | -62% | 18% of 15613 | +5995% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4687 | 4673 | -12% | -35% | 4608 | -37% | -60% | 4455 | -39% | -65% | 23% of 4677 | +19867% |
| pass | 10955 | 10929 | -19% | -42% | 10826 | -25% | -55% | 10518 | -30% | -60% | 16% of 10936 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11762 | 11728 | -19% | -51% | 11576 | -31% | -61% | 11182 | -34% | -65% | 17% of 11736 | +105% |
| yes | 3880 | 3874 | -10% | -1% | 3858 | -22% | -7% | 3791 | -26% | -15% | 23% of 3877 | +23670% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11315 | 11279 | -17% | -48% | 11137 | -29% | -59% | 10773 | -33% | -63% | 17% of 11290 | +105% |
| yes | 4301 | 4297 | -17% | -5% | 4271 | -28% | -21% | 4174 | -32% | -34% | 20% of 4297 | +21392% |
