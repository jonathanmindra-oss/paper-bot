# Coin tracker

Updated 2026-12-05 13:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5321 (each once, at first sight)
- Scam filter: 3852 pass, 1469 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 878 | 873 | -6% | -7% | 848 | -32% | -30% | 731 | -42% | -52% | 34% of 877 | +66% |
| jup_trend | 2153 | 2134 | -10% | -1% | 2114 | -16% | -3% | 1933 | -18% | -6% | 11% of 2134 | +43139% |
| soltracker | 2422 | 2403 | -14% | -50% | 2337 | -24% | -59% | 1999 | -37% | -64% | 14% of 2406 | +122% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5321 | 5278 | -11% | -9% | 5168 | -21% | -35% | 4541 | -29% | -49% | 16% of 5285 | +17703% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1469 | 1454 | -5% | -2% | 1433 | -27% | -15% | 1285 | -30% | -27% | 17% of 1455 | +63619% |
| pass | 3852 | 3824 | -14% | -15% | 3735 | -18% | -41% | 3256 | -29% | -52% | 15% of 3830 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3047 | 3025 | -15% | -48% | 2944 | -27% | -59% | 2510 | -39% | -64% | 16% of 3029 | +110% |
| yes | 2274 | 2253 | -7% | -0% | 2224 | -13% | -3% | 2031 | -17% | -5% | 15% of 2256 | +41007% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3154 | 3130 | -12% | -40% | 3040 | -24% | -56% | 2594 | -37% | -62% | 19% of 3137 | +107% |
| yes | 2153 | 2134 | -10% | -1% | 2114 | -16% | -3% | 1933 | -18% | -6% | 11% of 2134 | +43139% |
