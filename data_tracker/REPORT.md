# Coin tracker

Updated 2026-12-03 00:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3242 (each once, at first sight)
- Scam filter: 2277 pass, 965 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 444 | 432 | -1% | -29% | 385 | -45% | -62% | 278 | -44% | -67% | 32% of 436 | +92% |
| jup_trend | 1591 | 1581 | -8% | -0% | 1507 | -11% | -2% | 1334 | -11% | -2% | 8% of 1581 | +60496% |
| soltracker | 1308 | 1280 | -12% | -49% | 1166 | -11% | -59% | 857 | -38% | -62% | 12% of 1280 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3242 | 3194 | -9% | -5% | 2968 | -14% | -18% | 2402 | -23% | -22% | 13% of 3198 | +30778% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 965 | 953 | -0% | -1% | 897 | -20% | -4% | 739 | -17% | -5% | 15% of 953 | +101662% |
| pass | 2277 | 2241 | -13% | -9% | 2071 | -11% | -27% | 1663 | -26% | -35% | 12% of 2245 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1636 | 1598 | -12% | -50% | 1448 | -18% | -60% | 1065 | -40% | -64% | 15% of 1599 | +125% |
| yes | 1606 | 1596 | -6% | -0% | 1520 | -10% | -2% | 1337 | -9% | -1% | 10% of 1599 | +59979% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1651 | 1613 | -10% | -46% | 1461 | -17% | -58% | 1068 | -38% | -62% | 17% of 1617 | +124% |
| yes | 1591 | 1581 | -8% | -0% | 1507 | -11% | -2% | 1334 | -11% | -2% | 8% of 1581 | +60496% |
