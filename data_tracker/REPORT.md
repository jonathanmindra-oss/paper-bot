# Coin tracker

Updated 2026-12-06 09:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5869 (each once, at first sight)
- Scam filter: 4246 pass, 1623 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1028 | 1020 | -8% | -8% | 984 | -33% | -32% | 850 | -39% | -48% | 35% of 1024 | +66% |
| jup_trend | 2263 | 2257 | -10% | -1% | 2238 | -16% | -3% | 2116 | -20% | -7% | 11% of 2257 | +40752% |
| soltracker | 2727 | 2707 | -15% | -50% | 2647 | -25% | -59% | 2354 | -38% | -64% | 14% of 2710 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5869 | 5837 | -12% | -11% | 5726 | -22% | -37% | 5189 | -30% | -51% | 16% of 5844 | +15985% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1623 | 1612 | -5% | -2% | 1584 | -28% | -19% | 1437 | -30% | -33% | 18% of 1613 | +57565% |
| pass | 4246 | 4225 | -15% | -18% | 4142 | -20% | -42% | 3752 | -30% | -52% | 16% of 4231 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3455 | 3433 | -16% | -47% | 3349 | -28% | -59% | 2962 | -39% | -64% | 17% of 3437 | +106% |
| yes | 2414 | 2404 | -7% | -0% | 2377 | -14% | -3% | 2227 | -18% | -6% | 16% of 2407 | +38371% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3592 | 3566 | -14% | -40% | 3474 | -26% | -56% | 3059 | -37% | -61% | 20% of 3573 | +104% |
| yes | 2263 | 2257 | -10% | -1% | 2238 | -16% | -3% | 2116 | -20% | -7% | 11% of 2257 | +40752% |
