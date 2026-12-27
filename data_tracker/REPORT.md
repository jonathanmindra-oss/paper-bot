# Coin tracker

Updated 2026-12-27 18:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18667 (each once, at first sight)
- Scam filter: 12840 pass, 5827 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4911 | 4903 | -18% | -8% | 4882 | -30% | -33% | 4793 | -34% | -48% | 22% of 4903 | +18726% |
| soltracker | 12823 | 12790 | -19% | -51% | 12700 | -33% | -60% | 12358 | -36% | -64% | 16% of 12797 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18667 | 18623 | -18% | -43% | 18513 | -31% | -57% | 18090 | -35% | -63% | 18% of 18634 | +5012% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5827 | 5806 | -14% | -39% | 5768 | -40% | -61% | 5625 | -41% | -65% | 23% of 5810 | +15892% |
| pass | 12840 | 12817 | -20% | -44% | 12745 | -28% | -56% | 12465 | -32% | -61% | 16% of 12824 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14377 | 14340 | -20% | -51% | 14241 | -34% | -61% | 13868 | -37% | -65% | 17% of 14348 | +102% |
| yes | 4290 | 4283 | -11% | -2% | 4272 | -23% | -10% | 4222 | -27% | -19% | 24% of 4286 | +21385% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13730 | 13694 | -18% | -49% | 13605 | -32% | -59% | 13271 | -35% | -63% | 17% of 13705 | +102% |
| yes | 4911 | 4903 | -18% | -8% | 4882 | -30% | -33% | 4793 | -34% | -48% | 22% of 4903 | +18726% |
