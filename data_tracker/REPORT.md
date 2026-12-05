# Coin tracker

Updated 2026-12-05 18:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5481 (each once, at first sight)
- Scam filter: 3965 pass, 1516 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 920 | 902 | -7% | -7% | 873 | -31% | -28% | 797 | -41% | -51% | 34% of 906 | +65% |
| jup_trend | 2185 | 2179 | -10% | -1% | 2138 | -15% | -3% | 1975 | -19% | -6% | 11% of 2179 | +42655% |
| soltracker | 2513 | 2485 | -14% | -50% | 2404 | -24% | -59% | 2120 | -37% | -64% | 14% of 2488 | +121% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5481 | 5430 | -12% | -9% | 5283 | -21% | -35% | 4764 | -29% | -50% | 16% of 5437 | +17319% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1516 | 1503 | -5% | -2% | 1455 | -28% | -15% | 1338 | -30% | -31% | 17% of 1504 | +62658% |
| pass | 3965 | 3927 | -14% | -16% | 3828 | -18% | -41% | 3426 | -29% | -52% | 15% of 3933 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3167 | 3128 | -15% | -48% | 3026 | -27% | -59% | 2680 | -39% | -64% | 16% of 3132 | +109% |
| yes | 2314 | 2302 | -7% | -0% | 2257 | -13% | -3% | 2084 | -17% | -6% | 15% of 2305 | +40408% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3282 | 3237 | -13% | -40% | 3131 | -25% | -56% | 2775 | -37% | -62% | 19% of 3244 | +106% |
| yes | 2185 | 2179 | -10% | -1% | 2138 | -15% | -3% | 1975 | -19% | -6% | 11% of 2179 | +42655% |
