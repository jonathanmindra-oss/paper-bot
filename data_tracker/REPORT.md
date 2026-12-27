# Coin tracker

Updated 2026-12-27 07:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18439 (each once, at first sight)
- Scam filter: 12704 pass, 5735 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4873 | 4870 | -18% | -8% | 4840 | -30% | -32% | 4756 | -34% | -47% | 22% of 4870 | +18888% |
| soltracker | 12630 | 12603 | -19% | -51% | 12525 | -33% | -60% | 12115 | -35% | -64% | 16% of 12610 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18439 | 18405 | -18% | -43% | 18300 | -31% | -57% | 17816 | -34% | -63% | 18% of 18416 | +5070% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5735 | 5724 | -14% | -39% | 5692 | -39% | -61% | 5525 | -41% | -65% | 23% of 5728 | +16103% |
| pass | 12704 | 12681 | -20% | -44% | 12608 | -28% | -56% | 12291 | -32% | -61% | 16% of 12688 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14172 | 14142 | -20% | -51% | 14053 | -34% | -61% | 13619 | -37% | -65% | 17% of 14150 | +102% |
| yes | 4267 | 4263 | -11% | -2% | 4247 | -23% | -10% | 4197 | -27% | -19% | 24% of 4266 | +21511% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13540 | 13509 | -18% | -49% | 13434 | -32% | -59% | 13034 | -35% | -63% | 17% of 13520 | +102% |
| yes | 4873 | 4870 | -18% | -8% | 4840 | -30% | -32% | 4756 | -34% | -47% | 22% of 4870 | +18888% |
