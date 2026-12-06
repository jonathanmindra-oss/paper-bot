# Coin tracker

Updated 2026-12-06 17:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6074 (each once, at first sight)
- Scam filter: 4387 pass, 1687 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1101 | 1088 | -9% | -9% | 1044 | -33% | -33% | 902 | -39% | -47% | 35% of 1092 | +67% |
| jup_trend | 2297 | 2292 | -10% | -1% | 2268 | -14% | -3% | 2179 | -20% | -6% | 11% of 2292 | +40216% |
| soltracker | 2833 | 2814 | -15% | -49% | 2751 | -26% | -60% | 2486 | -38% | -64% | 15% of 2817 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6074 | 6040 | -12% | -11% | 5913 | -22% | -39% | 5431 | -30% | -51% | 17% of 6047 | +15484% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1687 | 1681 | -5% | -2% | 1639 | -29% | -21% | 1503 | -30% | -31% | 19% of 1682 | +55640% |
| pass | 4387 | 4359 | -15% | -19% | 4274 | -19% | -43% | 3928 | -30% | -52% | 16% of 4365 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3618 | 3592 | -16% | -47% | 3494 | -27% | -59% | 3129 | -39% | -64% | 17% of 3596 | +107% |
| yes | 2456 | 2448 | -7% | -0% | 2419 | -14% | -3% | 2302 | -17% | -6% | 16% of 2451 | +37707% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3763 | 3734 | -13% | -40% | 3631 | -27% | -56% | 3238 | -37% | -61% | 20% of 3741 | +104% |
| yes | 2297 | 2292 | -10% | -1% | 2268 | -14% | -3% | 2179 | -20% | -6% | 11% of 2292 | +40216% |
