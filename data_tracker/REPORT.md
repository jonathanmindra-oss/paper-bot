# Coin tracker

Updated 2026-12-03 05:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3402 (each once, at first sight)
- Scam filter: 2392 pass, 1010 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 484 | 473 | -2% | -28% | 429 | -44% | -58% | 310 | -46% | -68% | 32% of 477 | +90% |
| jup_trend | 1641 | 1616 | -8% | -0% | 1578 | -11% | -2% | 1398 | -12% | -2% | 9% of 1616 | +57777% |
| soltracker | 1383 | 1376 | -8% | -49% | 1270 | -15% | -60% | 922 | -38% | -62% | 12% of 1376 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3402 | 3360 | -8% | -6% | 3178 | -15% | -21% | 2557 | -24% | -24% | 13% of 3364 | +28751% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1010 | 997 | +2% | -1% | 950 | -21% | -5% | 781 | -18% | -6% | 15% of 997 | +95995% |
| pass | 2392 | 2363 | -12% | -10% | 2228 | -13% | -31% | 1776 | -26% | -35% | 12% of 2367 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1738 | 1726 | -10% | -50% | 1585 | -21% | -61% | 1151 | -41% | -64% | 15% of 1727 | +125% |
| yes | 1664 | 1634 | -6% | -0% | 1593 | -10% | -2% | 1406 | -10% | -2% | 11% of 1637 | +57233% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1761 | 1744 | -8% | -46% | 1600 | -19% | -58% | 1159 | -38% | -62% | 17% of 1748 | +124% |
| yes | 1641 | 1616 | -8% | -0% | 1578 | -11% | -2% | 1398 | -12% | -2% | 9% of 1616 | +57777% |
