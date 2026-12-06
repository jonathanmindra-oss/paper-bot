# Coin tracker

Updated 2026-12-06 03:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5746 (each once, at first sight)
- Scam filter: 4157 pass, 1589 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 994 | 983 | -8% | -7% | 936 | -32% | -29% | 841 | -39% | -49% | 34% of 987 | +65% |
| jup_trend | 2241 | 2238 | -10% | -1% | 2209 | -16% | -3% | 2088 | -20% | -7% | 11% of 2238 | +41286% |
| soltracker | 2654 | 2639 | -15% | -49% | 2557 | -25% | -59% | 2296 | -38% | -64% | 14% of 2642 | +119% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5746 | 5718 | -12% | -10% | 5563 | -21% | -36% | 5094 | -30% | -51% | 16% of 5725 | +16451% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1589 | 1583 | -5% | -2% | 1532 | -28% | -17% | 1420 | -30% | -33% | 17% of 1584 | +59513% |
| pass | 4157 | 4135 | -15% | -17% | 4031 | -19% | -42% | 3674 | -30% | -52% | 16% of 4141 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3360 | 3342 | -16% | -47% | 3229 | -27% | -59% | 2895 | -39% | -64% | 17% of 3346 | +107% |
| yes | 2386 | 2376 | -7% | -0% | 2334 | -13% | -3% | 2199 | -18% | -6% | 15% of 2379 | +39076% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3491 | 3466 | -13% | -40% | 3340 | -25% | -56% | 2992 | -37% | -61% | 19% of 3473 | +104% |
| yes | 2241 | 2238 | -10% | -1% | 2209 | -16% | -3% | 2088 | -20% | -7% | 11% of 2238 | +41286% |
