# Coin tracker

Updated 2026-12-01 08:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1796 (each once, at first sight)
- Scam filter: 1204 pass, 592 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 169 | 162 | -26% | -34% | 138 | -47% | -61% | 42 | -43% | -62% | 29% of 164 | +56% |
| jup_trend | 1068 | 1062 | -4% | -0% | 985 | -8% | -1% | 466 | -4% | +0% | 4% of 1062 | +92530% |
| soltracker | 596 | 582 | -20% | -45% | 518 | -33% | -59% | 141 | -20% | -61% | 12% of 582 | +70% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1796 | 1769 | -11% | -1% | 1606 | -18% | -5% | 641 | -10% | -3% | 9% of 1771 | +56777% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 592 | 585 | -3% | -0% | 537 | -13% | -1% | 230 | -3% | -0% | 11% of 585 | +169739% |
| pass | 1204 | 1184 | -15% | -3% | 1069 | -21% | -9% | 411 | -14% | -8% | 8% of 1186 | +32% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 727 | 710 | -23% | -48% | 617 | -36% | -60% | 165 | -25% | -62% | 14% of 711 | +68% |
| yes | 1069 | 1059 | -2% | -0% | 989 | -7% | -1% | 476 | -5% | +0% | 5% of 1060 | +92155% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 728 | 707 | -21% | -44% | 621 | -35% | -58% | 175 | -24% | -61% | 16% of 709 | +68% |
| yes | 1068 | 1062 | -4% | -0% | 985 | -8% | -1% | 466 | -4% | +0% | 4% of 1062 | +92530% |
