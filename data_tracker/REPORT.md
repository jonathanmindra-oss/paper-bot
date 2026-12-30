# Coin tracker

Updated 2026-12-30 07:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20283 (each once, at first sight)
- Scam filter: 13840 pass, 6443 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5248 | 5243 | -18% | -10% | 5218 | -31% | -38% | 5111 | -35% | -56% | 23% of 5243 | +18251% |
| soltracker | 14124 | 14099 | -19% | -51% | 14019 | -33% | -60% | 13610 | -37% | -64% | 16% of 14106 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20283 | 20249 | -18% | -44% | 20146 | -32% | -58% | 19634 | -36% | -63% | 18% of 20260 | +4800% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6443 | 6425 | -14% | -40% | 6392 | -40% | -61% | 6200 | -43% | -65% | 23% of 6429 | +14349% |
| pass | 13840 | 13824 | -20% | -44% | 13754 | -29% | -56% | 13434 | -32% | -61% | 16% of 13831 | +361% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15753 | 15725 | -21% | -51% | 15639 | -35% | -61% | 15205 | -38% | -65% | 17% of 15733 | +99% |
| yes | 4530 | 4524 | -11% | -2% | 4507 | -24% | -11% | 4429 | -28% | -21% | 24% of 4527 | +21115% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15009 | 14980 | -18% | -48% | 14902 | -33% | -59% | 14497 | -36% | -63% | 17% of 14991 | +99% |
| yes | 5248 | 5243 | -18% | -10% | 5218 | -31% | -38% | 5111 | -35% | -56% | 23% of 5243 | +18251% |
