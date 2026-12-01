# Coin tracker

Updated 2026-12-01 08:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1797 (each once, at first sight)
- Scam filter: 1204 pass, 593 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 170 | 162 | -26% | -34% | 138 | -47% | -61% | 43 | -44% | -63% | 29% of 164 | +56% |
| jup_trend | 1068 | 1062 | -4% | -0% | 987 | -8% | -1% | 488 | -4% | +0% | 4% of 1062 | +92342% |
| soltracker | 596 | 582 | -20% | -45% | 518 | -33% | -59% | 141 | -20% | -61% | 12% of 582 | +70% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1797 | 1769 | -11% | -1% | 1608 | -18% | -5% | 664 | -10% | -3% | 9% of 1771 | +56706% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 593 | 585 | -3% | -0% | 538 | -13% | -1% | 236 | -3% | -0% | 11% of 585 | +169423% |
| pass | 1204 | 1184 | -15% | -3% | 1070 | -21% | -9% | 428 | -13% | -7% | 8% of 1186 | +32% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 728 | 710 | -23% | -48% | 618 | -36% | -60% | 165 | -25% | -62% | 14% of 711 | +68% |
| yes | 1069 | 1059 | -2% | -0% | 990 | -7% | -1% | 499 | -5% | +0% | 5% of 1060 | +92062% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 729 | 707 | -21% | -44% | 621 | -35% | -58% | 176 | -25% | -61% | 16% of 709 | +68% |
| yes | 1068 | 1062 | -4% | -0% | 987 | -8% | -1% | 488 | -4% | +0% | 4% of 1062 | +92342% |
