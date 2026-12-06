# Coin tracker

Updated 2026-12-06 21:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6185 (each once, at first sight)
- Scam filter: 4461 pass, 1724 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1121 | 1113 | -9% | -10% | 1070 | -33% | -34% | 936 | -38% | -47% | 35% of 1117 | +69% |
| jup_trend | 2329 | 2322 | -10% | -1% | 2284 | -15% | -3% | 2206 | -20% | -6% | 12% of 2322 | +39935% |
| soltracker | 2898 | 2877 | -15% | -49% | 2801 | -27% | -60% | 2547 | -38% | -64% | 15% of 2880 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6185 | 6151 | -12% | -12% | 6003 | -22% | -39% | 5550 | -30% | -51% | 17% of 6158 | +15254% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1724 | 1718 | -6% | -2% | 1669 | -30% | -22% | 1530 | -30% | -33% | 19% of 1719 | +54643% |
| pass | 4461 | 4433 | -15% | -19% | 4334 | -19% | -43% | 4020 | -30% | -52% | 16% of 4439 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3701 | 3676 | -16% | -47% | 3568 | -28% | -59% | 3216 | -39% | -64% | 17% of 3680 | +108% |
| yes | 2484 | 2475 | -7% | -0% | 2435 | -14% | -3% | 2334 | -18% | -6% | 17% of 2478 | +37459% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3842 | 3815 | -14% | -40% | 3705 | -27% | -56% | 3330 | -37% | -61% | 20% of 3822 | +104% |
| yes | 2329 | 2322 | -10% | -1% | 2284 | -15% | -3% | 2206 | -20% | -6% | 12% of 2322 | +39935% |
