# Coin tracker

Updated 2026-12-27 06:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18415 (each once, at first sight)
- Scam filter: 12687 pass, 5728 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4869 | 4864 | -18% | -8% | 4832 | -30% | -32% | 4751 | -34% | -47% | 22% of 4864 | +18920% |
| soltracker | 12610 | 12588 | -19% | -51% | 12496 | -33% | -60% | 12097 | -35% | -64% | 16% of 12595 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18415 | 18385 | -18% | -43% | 18264 | -31% | -57% | 17793 | -34% | -63% | 18% of 18396 | +5079% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5728 | 5719 | -14% | -39% | 5681 | -39% | -61% | 5520 | -41% | -65% | 23% of 5723 | +16134% |
| pass | 12687 | 12666 | -20% | -44% | 12583 | -28% | -56% | 12273 | -31% | -61% | 16% of 12673 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14150 | 14125 | -20% | -51% | 14022 | -34% | -61% | 13600 | -37% | -65% | 17% of 14133 | +102% |
| yes | 4265 | 4260 | -11% | -2% | 4242 | -23% | -10% | 4193 | -27% | -19% | 24% of 4263 | +21536% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13520 | 13495 | -18% | -49% | 13406 | -32% | -59% | 13016 | -35% | -63% | 17% of 13506 | +102% |
| yes | 4869 | 4864 | -18% | -8% | 4832 | -30% | -32% | 4751 | -34% | -47% | 22% of 4864 | +18920% |
