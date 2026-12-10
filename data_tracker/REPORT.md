# Coin tracker

Updated 2026-12-10 23:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8635 (each once, at first sight)
- Scam filter: 6357 pass, 2278 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2927 | 2916 | -13% | -1% | 2870 | -21% | -6% | 2774 | -24% | -11% | 15% of 2916 | +31796% |
| soltracker | 4663 | 4637 | -16% | -49% | 4493 | -29% | -60% | 4134 | -32% | -64% | 15% of 4640 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8635 | 8594 | -14% | -23% | 8408 | -26% | -50% | 7961 | -29% | -55% | 18% of 8601 | +10915% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2278 | 2271 | -7% | -5% | 2228 | -33% | -41% | 2124 | -34% | -55% | 22% of 2272 | +40967% |
| pass | 6357 | 6323 | -17% | -30% | 6180 | -23% | -50% | 5837 | -28% | -56% | 16% of 6329 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5708 | 5678 | -18% | -48% | 5521 | -30% | -60% | 5133 | -33% | -64% | 17% of 5682 | +100% |
| yes | 2927 | 2916 | -8% | -1% | 2887 | -18% | -4% | 2828 | -22% | -8% | 20% of 2919 | +31605% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5682 | 5652 | -15% | -42% | 5512 | -29% | -57% | 5161 | -32% | -61% | 19% of 5659 | +98% |
| yes | 2927 | 2916 | -13% | -1% | 2870 | -21% | -6% | 2774 | -24% | -11% | 15% of 2916 | +31796% |
