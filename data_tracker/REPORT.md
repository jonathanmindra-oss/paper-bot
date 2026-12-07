# Coin tracker

Updated 2026-12-07 04:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6413 (each once, at first sight)
- Scam filter: 4645 pass, 1768 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1155 | 1142 | -9% | -9% | 1122 | -34% | -36% | 1003 | -40% | -49% | 36% of 1146 | +68% |
| jup_trend | 2392 | 2383 | -11% | -1% | 2343 | -15% | -3% | 2247 | -20% | -6% | 12% of 2383 | +38931% |
| soltracker | 3029 | 3014 | -15% | -49% | 2912 | -27% | -60% | 2664 | -39% | -64% | 15% of 3017 | +116% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6413 | 6376 | -13% | -13% | 6214 | -23% | -41% | 5769 | -31% | -51% | 17% of 6383 | +14738% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1768 | 1762 | -5% | -2% | 1728 | -30% | -24% | 1594 | -31% | -36% | 20% of 1763 | +52782% |
| pass | 4645 | 4614 | -16% | -20% | 4486 | -20% | -45% | 4175 | -31% | -53% | 16% of 4620 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3867 | 3845 | -16% | -47% | 3724 | -28% | -59% | 3378 | -40% | -64% | 17% of 3849 | +107% |
| yes | 2546 | 2531 | -7% | -0% | 2490 | -15% | -3% | 2391 | -18% | -6% | 17% of 2534 | +36633% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4007 | 3979 | -14% | -40% | 3857 | -28% | -56% | 3508 | -38% | -61% | 20% of 3986 | +103% |
| yes | 2392 | 2383 | -11% | -1% | 2343 | -15% | -3% | 2247 | -20% | -6% | 12% of 2383 | +38931% |
