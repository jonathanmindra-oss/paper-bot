# Coin tracker

Updated 2026-12-10 14:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8313 (each once, at first sight)
- Scam filter: 6107 pass, 2206 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2838 | 2833 | -13% | -1% | 2817 | -20% | -6% | 2713 | -24% | -10% | 15% of 2833 | +32393% |
| soltracker | 4423 | 4398 | -17% | -49% | 4312 | -29% | -59% | 3956 | -31% | -64% | 15% of 4401 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8313 | 8280 | -14% | -21% | 8178 | -25% | -49% | 7725 | -29% | -55% | 18% of 8287 | +11220% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2206 | 2201 | -6% | -4% | 2177 | -33% | -40% | 2066 | -33% | -54% | 22% of 2202 | +41924% |
| pass | 6107 | 6079 | -17% | -29% | 6001 | -23% | -50% | 5659 | -27% | -55% | 16% of 6085 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5445 | 5417 | -18% | -48% | 5326 | -30% | -59% | 4937 | -33% | -64% | 17% of 5421 | +101% |
| yes | 2868 | 2863 | -8% | -0% | 2852 | -17% | -3% | 2788 | -22% | -8% | 19% of 2866 | +31992% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5449 | 5421 | -15% | -41% | 5335 | -28% | -56% | 4998 | -32% | -61% | 19% of 5428 | +98% |
| yes | 2838 | 2833 | -13% | -1% | 2817 | -20% | -6% | 2713 | -24% | -10% | 15% of 2833 | +32393% |
