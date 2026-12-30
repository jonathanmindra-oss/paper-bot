# Coin tracker

Updated 2026-12-30 12:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20368 (each once, at first sight)
- Scam filter: 13894 pass, 6474 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5261 | 5258 | -18% | -11% | 5243 | -31% | -39% | 5128 | -35% | -56% | 23% of 5258 | +18165% |
| soltracker | 14197 | 14172 | -20% | -51% | 14086 | -33% | -60% | 13683 | -37% | -64% | 16% of 14179 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20368 | 20336 | -18% | -44% | 20236 | -32% | -58% | 19724 | -36% | -63% | 18% of 20347 | +4779% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6474 | 6460 | -15% | -40% | 6417 | -40% | -61% | 6229 | -43% | -65% | 23% of 6464 | +14294% |
| pass | 13894 | 13876 | -20% | -44% | 13819 | -29% | -56% | 13495 | -32% | -61% | 16% of 13883 | +360% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15831 | 15804 | -21% | -51% | 15713 | -35% | -61% | 15284 | -38% | -65% | 17% of 15812 | +99% |
| yes | 4537 | 4532 | -11% | -2% | 4523 | -24% | -12% | 4440 | -28% | -21% | 24% of 4535 | +21041% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15081 | 15052 | -19% | -49% | 14967 | -33% | -59% | 14570 | -36% | -63% | 17% of 15063 | +99% |
| yes | 5261 | 5258 | -18% | -11% | 5243 | -31% | -39% | 5128 | -35% | -56% | 23% of 5258 | +18165% |
