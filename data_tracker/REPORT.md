# Coin tracker

Updated 2026-12-27 16:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18620 (each once, at first sight)
- Scam filter: 12817 pass, 5803 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4902 | 4898 | -18% | -8% | 4877 | -30% | -33% | 4786 | -34% | -48% | 22% of 4898 | +18745% |
| soltracker | 12784 | 12764 | -19% | -51% | 12674 | -33% | -60% | 12308 | -35% | -64% | 16% of 12771 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18620 | 18592 | -18% | -43% | 18482 | -31% | -57% | 18034 | -35% | -62% | 18% of 18603 | +5021% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5803 | 5795 | -14% | -39% | 5753 | -40% | -61% | 5598 | -41% | -65% | 23% of 5799 | +15933% |
| pass | 12817 | 12797 | -20% | -44% | 12729 | -28% | -56% | 12436 | -32% | -61% | 16% of 12804 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14335 | 14311 | -20% | -51% | 14215 | -34% | -61% | 13818 | -37% | -65% | 17% of 14319 | +102% |
| yes | 4285 | 4281 | -11% | -2% | 4267 | -23% | -10% | 4216 | -27% | -19% | 24% of 4284 | +21410% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13692 | 13668 | -18% | -49% | 13579 | -32% | -59% | 13222 | -35% | -63% | 17% of 13679 | +102% |
| yes | 4902 | 4898 | -18% | -8% | 4877 | -30% | -33% | 4786 | -34% | -48% | 22% of 4898 | +18745% |
