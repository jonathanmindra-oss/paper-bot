# Coin tracker

Updated 2026-12-27 17:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18647 (each once, at first sight)
- Scam filter: 12831 pass, 5816 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4907 | 4902 | -18% | -8% | 4880 | -30% | -33% | 4791 | -34% | -48% | 22% of 4902 | +18734% |
| soltracker | 12806 | 12777 | -19% | -51% | 12686 | -33% | -60% | 12344 | -35% | -64% | 16% of 12784 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18647 | 18609 | -18% | -43% | 18497 | -31% | -57% | 18074 | -35% | -63% | 18% of 18620 | +5017% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5816 | 5799 | -14% | -39% | 5760 | -40% | -61% | 5620 | -41% | -65% | 23% of 5803 | +15914% |
| pass | 12831 | 12810 | -20% | -44% | 12737 | -28% | -56% | 12454 | -32% | -61% | 16% of 12817 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14358 | 14327 | -20% | -51% | 14227 | -34% | -61% | 13854 | -37% | -65% | 17% of 14335 | +102% |
| yes | 4289 | 4282 | -11% | -2% | 4270 | -23% | -10% | 4220 | -28% | -19% | 24% of 4285 | +21395% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13714 | 13681 | -18% | -49% | 13591 | -32% | -59% | 13257 | -35% | -63% | 17% of 13692 | +102% |
| yes | 4907 | 4902 | -18% | -8% | 4880 | -30% | -33% | 4791 | -34% | -48% | 22% of 4902 | +18734% |
