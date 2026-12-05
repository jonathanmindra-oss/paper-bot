# Coin tracker

Updated 2026-12-05 16:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5403 (each once, at first sight)
- Scam filter: 3908 pass, 1495 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 896 | 885 | -6% | -7% | 864 | -31% | -29% | 781 | -41% | -52% | 34% of 889 | +65% |
| jup_trend | 2169 | 2163 | -10% | -1% | 2124 | -15% | -3% | 1953 | -19% | -6% | 11% of 2163 | +42936% |
| soltracker | 2471 | 2454 | -14% | -50% | 2371 | -24% | -59% | 2049 | -37% | -64% | 14% of 2457 | +121% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5403 | 5369 | -12% | -9% | 5228 | -21% | -35% | 4657 | -29% | -50% | 16% of 5376 | +17500% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1495 | 1485 | -5% | -2% | 1442 | -27% | -15% | 1316 | -29% | -31% | 17% of 1486 | +63222% |
| pass | 3908 | 3884 | -14% | -15% | 3786 | -18% | -41% | 3341 | -29% | -52% | 15% of 3890 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3109 | 3087 | -15% | -48% | 2988 | -27% | -59% | 2597 | -38% | -64% | 16% of 3091 | +109% |
| yes | 2294 | 2282 | -7% | -0% | 2240 | -13% | -3% | 2060 | -17% | -6% | 15% of 2285 | +40714% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3220 | 3192 | -12% | -40% | 3090 | -24% | -56% | 2690 | -37% | -62% | 19% of 3199 | +107% |
| yes | 2169 | 2163 | -10% | -1% | 2124 | -15% | -3% | 1953 | -19% | -6% | 11% of 2163 | +42936% |
