# Coin tracker

Updated 2026-12-05 15:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5353 (each once, at first sight)
- Scam filter: 3872 pass, 1481 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 886 | 876 | -6% | -7% | 850 | -32% | -29% | 750 | -42% | -52% | 34% of 880 | +66% |
| jup_trend | 2158 | 2155 | -10% | -1% | 2117 | -16% | -3% | 1941 | -18% | -6% | 11% of 2155 | +43078% |
| soltracker | 2442 | 2419 | -14% | -50% | 2354 | -24% | -59% | 2020 | -37% | -64% | 14% of 2422 | +122% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5353 | 5318 | -11% | -9% | 5190 | -21% | -35% | 4587 | -29% | -50% | 16% of 5325 | +17628% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1481 | 1468 | -5% | -2% | 1437 | -27% | -15% | 1295 | -29% | -28% | 17% of 1469 | +63442% |
| pass | 3872 | 3850 | -14% | -15% | 3753 | -18% | -41% | 3292 | -29% | -52% | 15% of 3856 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3074 | 3046 | -15% | -48% | 2962 | -26% | -59% | 2547 | -38% | -64% | 16% of 3050 | +110% |
| yes | 2279 | 2272 | -7% | -0% | 2228 | -13% | -3% | 2040 | -17% | -5% | 15% of 2275 | +40933% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3181 | 3149 | -12% | -40% | 3059 | -24% | -56% | 2632 | -37% | -62% | 19% of 3156 | +107% |
| yes | 2158 | 2155 | -10% | -1% | 2117 | -16% | -3% | 1941 | -18% | -6% | 11% of 2155 | +43078% |
