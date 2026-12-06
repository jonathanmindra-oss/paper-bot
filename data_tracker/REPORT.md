# Coin tracker

Updated 2026-12-06 13:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5956 (each once, at first sight)
- Scam filter: 4302 pass, 1654 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1061 | 1052 | -9% | -9% | 1016 | -33% | -32% | 873 | -39% | -46% | 35% of 1056 | +66% |
| jup_trend | 2273 | 2268 | -10% | -1% | 2256 | -16% | -3% | 2152 | -20% | -6% | 11% of 2268 | +40427% |
| soltracker | 2773 | 2753 | -15% | -50% | 2702 | -26% | -59% | 2412 | -39% | -64% | 15% of 2756 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5956 | 5923 | -12% | -11% | 5827 | -22% | -38% | 5305 | -30% | -51% | 17% of 5930 | +15710% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1654 | 1642 | -5% | -2% | 1610 | -29% | -19% | 1465 | -30% | -31% | 19% of 1643 | +56639% |
| pass | 4302 | 4281 | -15% | -18% | 4217 | -20% | -43% | 3840 | -30% | -52% | 16% of 4287 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3531 | 3503 | -16% | -47% | 3425 | -28% | -59% | 3035 | -40% | -64% | 17% of 3507 | +106% |
| yes | 2425 | 2420 | -7% | -0% | 2402 | -14% | -3% | 2270 | -18% | -6% | 16% of 2423 | +37972% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3669 | 3641 | -13% | -40% | 3557 | -26% | -56% | 3139 | -38% | -61% | 20% of 3648 | +104% |
| yes | 2273 | 2268 | -10% | -1% | 2256 | -16% | -3% | 2152 | -20% | -6% | 11% of 2268 | +40427% |
