# Coin tracker

Updated 2026-12-06 05:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5802 (each once, at first sight)
- Scam filter: 4198 pass, 1604 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1014 | 1004 | -8% | -8% | 948 | -32% | -30% | 842 | -39% | -49% | 35% of 1008 | +64% |
| jup_trend | 2250 | 2247 | -10% | -1% | 2222 | -16% | -3% | 2098 | -20% | -7% | 11% of 2247 | +41045% |
| soltracker | 2684 | 2663 | -15% | -50% | 2597 | -25% | -59% | 2321 | -38% | -64% | 14% of 2666 | +119% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5802 | 5769 | -12% | -10% | 5626 | -22% | -37% | 5130 | -30% | -51% | 16% of 5776 | +16268% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1604 | 1595 | -6% | -2% | 1549 | -28% | -18% | 1425 | -30% | -33% | 18% of 1596 | +58862% |
| pass | 4198 | 4174 | -15% | -18% | 4077 | -19% | -42% | 3705 | -30% | -52% | 16% of 4180 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3407 | 3378 | -16% | -47% | 3274 | -27% | -59% | 2927 | -39% | -64% | 17% of 3382 | +107% |
| yes | 2395 | 2391 | -7% | -0% | 2352 | -13% | -3% | 2203 | -18% | -6% | 16% of 2394 | +38777% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3538 | 3508 | -14% | -40% | 3390 | -25% | -56% | 3018 | -37% | -61% | 20% of 3515 | +104% |
| yes | 2250 | 2247 | -10% | -1% | 2222 | -16% | -3% | 2098 | -20% | -7% | 11% of 2247 | +41045% |
