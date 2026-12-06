# Coin tracker

Updated 2026-12-06 15:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5998 (each once, at first sight)
- Scam filter: 4333 pass, 1665 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1071 | 1060 | -8% | -9% | 1024 | -33% | -32% | 884 | -39% | -47% | 35% of 1064 | +66% |
| jup_trend | 2283 | 2279 | -10% | -1% | 2264 | -16% | -3% | 2160 | -20% | -6% | 11% of 2279 | +40285% |
| soltracker | 2796 | 2776 | -15% | -50% | 2725 | -26% | -60% | 2440 | -39% | -64% | 15% of 2779 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5998 | 5964 | -12% | -11% | 5864 | -23% | -38% | 5351 | -30% | -51% | 17% of 5971 | +15611% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1665 | 1657 | -5% | -2% | 1622 | -29% | -21% | 1482 | -30% | -33% | 19% of 1658 | +56222% |
| pass | 4333 | 4307 | -15% | -18% | 4242 | -20% | -43% | 3869 | -30% | -52% | 16% of 4313 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3561 | 3535 | -15% | -47% | 3453 | -28% | -59% | 3072 | -40% | -64% | 17% of 3539 | +106% |
| yes | 2437 | 2429 | -7% | -0% | 2411 | -14% | -3% | 2279 | -18% | -6% | 16% of 2432 | +37831% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3701 | 3671 | -13% | -40% | 3586 | -27% | -56% | 3177 | -38% | -61% | 20% of 3678 | +104% |
| yes | 2283 | 2279 | -10% | -1% | 2264 | -16% | -3% | 2160 | -20% | -6% | 11% of 2279 | +40285% |
