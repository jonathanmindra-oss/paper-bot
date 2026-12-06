# Coin tracker

Updated 2026-12-06 06:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5815 (each once, at first sight)
- Scam filter: 4207 pass, 1608 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1016 | 1009 | -8% | -8% | 956 | -32% | -30% | 844 | -39% | -48% | 35% of 1013 | +64% |
| jup_trend | 2254 | 2250 | -10% | -1% | 2227 | -16% | -3% | 2106 | -20% | -7% | 11% of 2250 | +40952% |
| soltracker | 2692 | 2670 | -15% | -50% | 2605 | -25% | -59% | 2326 | -38% | -64% | 14% of 2673 | +119% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5815 | 5783 | -12% | -10% | 5647 | -22% | -37% | 5145 | -30% | -51% | 16% of 5790 | +16208% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1608 | 1599 | -5% | -2% | 1556 | -28% | -18% | 1428 | -30% | -33% | 18% of 1600 | +58598% |
| pass | 4207 | 4184 | -15% | -18% | 4091 | -19% | -42% | 3717 | -30% | -52% | 16% of 4190 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3415 | 3391 | -16% | -47% | 3289 | -28% | -59% | 2931 | -39% | -64% | 17% of 3395 | +107% |
| yes | 2400 | 2392 | -7% | -0% | 2358 | -14% | -3% | 2214 | -18% | -6% | 16% of 2395 | +38679% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3547 | 3519 | -14% | -40% | 3406 | -26% | -56% | 3025 | -37% | -61% | 20% of 3526 | +104% |
| yes | 2254 | 2250 | -10% | -1% | 2227 | -16% | -3% | 2106 | -20% | -7% | 11% of 2250 | +40952% |
