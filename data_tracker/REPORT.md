# Coin tracker

Updated 2027-01-01 07:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21327 (each once, at first sight)
- Scam filter: 14559 pass, 6768 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5511 | 5505 | -19% | -13% | 5484 | -32% | -44% | 5378 | -36% | -61% | 24% of 5505 | +17370% |
| soltracker | 14917 | 14896 | -19% | -50% | 14832 | -33% | -59% | 14550 | -37% | -64% | 15% of 14903 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21327 | 21296 | -18% | -44% | 21212 | -32% | -58% | 20828 | -36% | -63% | 19% of 21307 | +4563% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6768 | 6762 | -15% | -40% | 6731 | -40% | -60% | 6610 | -43% | -65% | 23% of 6766 | +13631% |
| pass | 14559 | 14534 | -20% | -44% | 14481 | -29% | -56% | 14218 | -33% | -62% | 17% of 14541 | +347% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16612 | 16585 | -20% | -51% | 16516 | -35% | -60% | 16211 | -38% | -65% | 17% of 16593 | +98% |
| yes | 4715 | 4711 | -12% | -2% | 4696 | -25% | -13% | 4617 | -28% | -23% | 25% of 4714 | +20268% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15790 | 15765 | -18% | -48% | 15702 | -32% | -58% | 15424 | -36% | -63% | 17% of 15776 | +98% |
| yes | 5511 | 5505 | -19% | -13% | 5484 | -32% | -44% | 5378 | -36% | -61% | 24% of 5505 | +17370% |
