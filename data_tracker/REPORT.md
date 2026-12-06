# Coin tracker

Updated 2026-12-06 10:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5896 (each once, at first sight)
- Scam filter: 4263 pass, 1633 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1034 | 1027 | -8% | -8% | 1003 | -33% | -31% | 864 | -39% | -47% | 35% of 1031 | +65% |
| jup_trend | 2265 | 2265 | -10% | -1% | 2247 | -16% | -3% | 2124 | -20% | -6% | 11% of 2265 | +40589% |
| soltracker | 2746 | 2731 | -15% | -50% | 2664 | -26% | -59% | 2371 | -39% | -64% | 14% of 2734 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5896 | 5874 | -12% | -11% | 5769 | -22% | -38% | 5228 | -30% | -51% | 16% of 5881 | +15867% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1633 | 1629 | -5% | -2% | 1594 | -28% | -19% | 1442 | -30% | -33% | 18% of 1630 | +57204% |
| pass | 4263 | 4245 | -15% | -18% | 4175 | -20% | -42% | 3786 | -30% | -52% | 16% of 4251 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3478 | 3460 | -16% | -47% | 3378 | -28% | -59% | 2988 | -40% | -64% | 17% of 3464 | +106% |
| yes | 2418 | 2414 | -7% | -0% | 2391 | -14% | -3% | 2240 | -18% | -6% | 16% of 2417 | +38146% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3617 | 3595 | -13% | -40% | 3508 | -26% | -56% | 3090 | -37% | -61% | 20% of 3602 | +103% |
| yes | 2265 | 2265 | -10% | -1% | 2247 | -16% | -3% | 2124 | -20% | -6% | 11% of 2265 | +40589% |
