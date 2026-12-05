# Coin tracker

Updated 2026-12-05 17:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5419 (each once, at first sight)
- Scam filter: 3918 pass, 1501 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 900 | 892 | -7% | -7% | 866 | -31% | -28% | 790 | -41% | -52% | 34% of 896 | +65% |
| jup_trend | 2177 | 2168 | -10% | -1% | 2130 | -16% | -3% | 1958 | -19% | -6% | 11% of 2168 | +42815% |
| soltracker | 2476 | 2461 | -14% | -50% | 2376 | -24% | -59% | 2088 | -37% | -64% | 14% of 2464 | +121% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5419 | 5388 | -12% | -9% | 5241 | -21% | -35% | 4708 | -29% | -50% | 16% of 5395 | +17457% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1501 | 1492 | -5% | -2% | 1444 | -27% | -15% | 1325 | -29% | -31% | 17% of 1493 | +63135% |
| pass | 3918 | 3896 | -14% | -15% | 3797 | -18% | -41% | 3383 | -29% | -52% | 15% of 3902 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3116 | 3098 | -15% | -48% | 2995 | -27% | -59% | 2642 | -39% | -64% | 16% of 3102 | +109% |
| yes | 2303 | 2290 | -7% | -0% | 2246 | -13% | -3% | 2066 | -17% | -6% | 15% of 2293 | +40605% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3228 | 3206 | -13% | -40% | 3097 | -24% | -56% | 2736 | -37% | -62% | 19% of 3213 | +106% |
| yes | 2177 | 2168 | -10% | -1% | 2130 | -16% | -3% | 1958 | -19% | -6% | 11% of 2168 | +42815% |
