# Coin tracker

Updated 2026-12-27 17:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18634 (each once, at first sight)
- Scam filter: 12824 pass, 5810 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4903 | 4900 | -18% | -8% | 4879 | -30% | -33% | 4788 | -34% | -48% | 22% of 4900 | +18738% |
| soltracker | 12797 | 12764 | -19% | -51% | 12674 | -33% | -60% | 12328 | -35% | -64% | 16% of 12771 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18634 | 18594 | -18% | -43% | 18484 | -31% | -57% | 18056 | -35% | -63% | 18% of 18605 | +5020% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5810 | 5795 | -14% | -39% | 5755 | -40% | -61% | 5609 | -41% | -65% | 23% of 5799 | +15928% |
| pass | 12824 | 12799 | -20% | -44% | 12729 | -28% | -56% | 12447 | -32% | -61% | 16% of 12806 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14348 | 14313 | -20% | -51% | 14215 | -34% | -61% | 13838 | -37% | -65% | 17% of 14321 | +102% |
| yes | 4286 | 4281 | -11% | -2% | 4269 | -23% | -10% | 4218 | -28% | -19% | 24% of 4284 | +21400% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13705 | 13668 | -18% | -49% | 13579 | -32% | -59% | 13242 | -35% | -63% | 17% of 13679 | +102% |
| yes | 4903 | 4900 | -18% | -8% | 4879 | -30% | -33% | 4788 | -34% | -48% | 22% of 4900 | +18738% |
