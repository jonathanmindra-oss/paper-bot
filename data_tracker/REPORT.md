# Coin tracker

Updated 2026-12-05 16:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5393 (each once, at first sight)
- Scam filter: 3902 pass, 1491 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 895 | 884 | -6% | -7% | 864 | -31% | -29% | 778 | -42% | -52% | 34% of 888 | +65% |
| jup_trend | 2167 | 2160 | -10% | -1% | 2124 | -15% | -3% | 1953 | -19% | -6% | 11% of 2160 | +42936% |
| soltracker | 2464 | 2439 | -14% | -50% | 2364 | -24% | -59% | 2049 | -37% | -64% | 14% of 2442 | +122% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5393 | 5350 | -12% | -9% | 5221 | -21% | -35% | 4654 | -29% | -50% | 16% of 5357 | +17524% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1491 | 1482 | -5% | -2% | 1441 | -27% | -15% | 1316 | -29% | -31% | 17% of 1483 | +63266% |
| pass | 3902 | 3868 | -14% | -15% | 3780 | -18% | -41% | 3338 | -29% | -52% | 15% of 3874 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3101 | 3071 | -15% | -48% | 2981 | -26% | -59% | 2594 | -38% | -64% | 16% of 3075 | +110% |
| yes | 2292 | 2279 | -7% | -0% | 2240 | -13% | -3% | 2060 | -17% | -6% | 15% of 2282 | +40714% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3212 | 3176 | -12% | -40% | 3083 | -24% | -56% | 2687 | -37% | -62% | 19% of 3183 | +107% |
| yes | 2167 | 2160 | -10% | -1% | 2124 | -15% | -3% | 1953 | -19% | -6% | 11% of 2160 | +42936% |
