# Coin tracker

Updated 2026-12-07 23:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6866 (each once, at first sight)
- Scam filter: 5011 pass, 1855 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1125 | -41% | -51% | 36% of 1242 | +63% |
| jup_trend | 2503 | 2494 | -11% | -1% | 2454 | -17% | -4% | 2346 | -19% | -7% | 13% of 2494 | +37173% |
| soltracker | 3291 | 3266 | -15% | -48% | 3175 | -29% | -60% | 2929 | -40% | -64% | 15% of 3269 | +113% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6866 | 6829 | -13% | -13% | 6700 | -24% | -41% | 6237 | -31% | -52% | 18% of 6836 | +13674% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1855 | 1851 | -5% | -2% | 1825 | -31% | -27% | 1732 | -33% | -43% | 20% of 1852 | +49985% |
| pass | 5011 | 4978 | -15% | -20% | 4875 | -21% | -44% | 4505 | -31% | -53% | 17% of 4984 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4217 | 4189 | -16% | -46% | 4083 | -29% | -59% | 3744 | -39% | -64% | 17% of 4193 | +103% |
| yes | 2649 | 2640 | -7% | -0% | 2617 | -15% | -3% | 2493 | -19% | -7% | 19% of 2643 | +34858% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4349 | 4321 | -14% | -38% | 4232 | -28% | -56% | 3877 | -39% | -61% | 20% of 4328 | +100% |
| yes | 2503 | 2494 | -11% | -1% | 2454 | -17% | -4% | 2346 | -19% | -7% | 13% of 2494 | +37173% |
