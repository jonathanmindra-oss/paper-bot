# Coin tracker

Updated 2026-12-10 16:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8361 (each once, at first sight)
- Scam filter: 6145 pass, 2216 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2850 | 2840 | -13% | -1% | 2824 | -20% | -6% | 2720 | -24% | -11% | 15% of 2840 | +32313% |
| soltracker | 4460 | 4432 | -17% | -49% | 4348 | -29% | -59% | 3987 | -31% | -64% | 15% of 4435 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8361 | 8320 | -15% | -21% | 8221 | -25% | -49% | 7763 | -29% | -55% | 18% of 8327 | +11161% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2216 | 2207 | -6% | -4% | 2186 | -33% | -40% | 2075 | -33% | -54% | 22% of 2208 | +41752% |
| pass | 6145 | 6113 | -18% | -29% | 6035 | -23% | -50% | 5688 | -27% | -55% | 16% of 6119 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5484 | 5454 | -18% | -48% | 5363 | -30% | -59% | 4971 | -33% | -64% | 17% of 5458 | +100% |
| yes | 2877 | 2866 | -8% | -1% | 2858 | -17% | -3% | 2792 | -22% | -8% | 19% of 2869 | +31925% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5485 | 5454 | -15% | -41% | 5371 | -28% | -56% | 5029 | -32% | -61% | 19% of 5461 | +98% |
| yes | 2850 | 2840 | -13% | -1% | 2824 | -20% | -6% | 2720 | -24% | -11% | 15% of 2840 | +32313% |
