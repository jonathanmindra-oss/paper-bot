# Coin tracker

Updated 2026-12-05 17:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5431 (each once, at first sight)
- Scam filter: 3928 pass, 1503 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 901 | 893 | -7% | -7% | 870 | -31% | -28% | 790 | -41% | -52% | 34% of 897 | +65% |
| jup_trend | 2178 | 2172 | -10% | -1% | 2130 | -16% | -3% | 1962 | -19% | -6% | 11% of 2172 | +42815% |
| soltracker | 2488 | 2468 | -14% | -50% | 2386 | -24% | -59% | 2088 | -37% | -64% | 14% of 2471 | +121% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5431 | 5400 | -12% | -9% | 5254 | -21% | -35% | 4712 | -29% | -50% | 16% of 5407 | +17414% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1503 | 1496 | -5% | -2% | 1446 | -27% | -15% | 1325 | -29% | -31% | 17% of 1497 | +63048% |
| pass | 3928 | 3904 | -14% | -15% | 3808 | -18% | -41% | 3387 | -29% | -52% | 15% of 3910 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3128 | 3105 | -15% | -48% | 3007 | -27% | -59% | 2642 | -39% | -64% | 16% of 3109 | +109% |
| yes | 2303 | 2295 | -7% | -0% | 2247 | -13% | -3% | 2070 | -17% | -6% | 15% of 2298 | +40587% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3239 | 3214 | -13% | -40% | 3110 | -24% | -56% | 2736 | -37% | -62% | 19% of 3221 | +106% |
| yes | 2178 | 2172 | -10% | -1% | 2130 | -16% | -3% | 1962 | -19% | -6% | 11% of 2172 | +42815% |
