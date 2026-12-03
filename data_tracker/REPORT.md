# Coin tracker

Updated 2026-12-03 00:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3229 (each once, at first sight)
- Scam filter: 2267 pass, 962 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 442 | 429 | -2% | -29% | 385 | -45% | -62% | 276 | -44% | -66% | 32% of 433 | +92% |
| jup_trend | 1590 | 1578 | -8% | -0% | 1501 | -11% | -2% | 1332 | -11% | -2% | 8% of 1578 | +60738% |
| soltracker | 1297 | 1270 | -11% | -49% | 1166 | -11% | -59% | 845 | -38% | -62% | 12% of 1270 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3229 | 3178 | -9% | -5% | 2962 | -14% | -18% | 2387 | -23% | -22% | 13% of 3182 | +30840% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 962 | 950 | -0% | -1% | 897 | -20% | -4% | 733 | -17% | -5% | 15% of 950 | +101662% |
| pass | 2267 | 2228 | -13% | -9% | 2065 | -11% | -27% | 1654 | -26% | -35% | 12% of 2232 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1625 | 1585 | -12% | -50% | 1446 | -18% | -60% | 1053 | -41% | -64% | 15% of 1586 | +125% |
| yes | 1604 | 1593 | -6% | -0% | 1516 | -10% | -2% | 1334 | -9% | -1% | 10% of 1596 | +60137% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1639 | 1600 | -10% | -46% | 1461 | -17% | -58% | 1055 | -38% | -62% | 17% of 1604 | +124% |
| yes | 1590 | 1578 | -8% | -0% | 1501 | -11% | -2% | 1332 | -11% | -2% | 8% of 1578 | +60738% |
