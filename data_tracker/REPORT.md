# Coin tracker

Updated 2026-12-10 12:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8258 (each once, at first sight)
- Scam filter: 6064 pass, 2194 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2830 | 2827 | -13% | -1% | 2808 | -20% | -6% | 2707 | -24% | -10% | 15% of 2827 | +32497% |
| soltracker | 4375 | 4353 | -17% | -49% | 4270 | -29% | -59% | 3916 | -31% | -64% | 15% of 4356 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8258 | 8229 | -14% | -21% | 8128 | -25% | -49% | 7679 | -29% | -55% | 18% of 8236 | +11288% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2194 | 2186 | -6% | -4% | 2166 | -33% | -40% | 2056 | -33% | -53% | 22% of 2187 | +42136% |
| pass | 6064 | 6043 | -17% | -28% | 5962 | -23% | -50% | 5623 | -27% | -55% | 16% of 6049 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5395 | 5370 | -18% | -48% | 5281 | -30% | -59% | 4894 | -33% | -64% | 17% of 5374 | +101% |
| yes | 2863 | 2859 | -8% | -0% | 2847 | -18% | -3% | 2785 | -22% | -8% | 19% of 2862 | +32048% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5402 | 5376 | -15% | -41% | 5294 | -28% | -56% | 4958 | -31% | -61% | 20% of 5383 | +99% |
| yes | 2830 | 2827 | -13% | -1% | 2808 | -20% | -6% | 2707 | -24% | -10% | 15% of 2827 | +32497% |
