# Coin tracker

Updated 2026-12-05 18:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5465 (each once, at first sight)
- Scam filter: 3954 pass, 1511 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 917 | 897 | -7% | -7% | 873 | -31% | -28% | 797 | -41% | -51% | 34% of 901 | +65% |
| jup_trend | 2183 | 2178 | -10% | -1% | 2134 | -15% | -3% | 1973 | -19% | -6% | 11% of 2178 | +42735% |
| soltracker | 2501 | 2485 | -14% | -50% | 2404 | -24% | -59% | 2106 | -37% | -64% | 14% of 2488 | +121% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5465 | 5424 | -12% | -9% | 5279 | -21% | -35% | 4748 | -29% | -50% | 16% of 5431 | +17332% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1511 | 1502 | -5% | -2% | 1454 | -28% | -15% | 1335 | -30% | -31% | 17% of 1503 | +62701% |
| pass | 3954 | 3922 | -14% | -16% | 3825 | -18% | -41% | 3413 | -29% | -52% | 15% of 3928 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3154 | 3124 | -15% | -48% | 3026 | -27% | -59% | 2665 | -39% | -64% | 16% of 3128 | +109% |
| yes | 2311 | 2300 | -7% | -0% | 2253 | -13% | -3% | 2083 | -17% | -6% | 15% of 2303 | +40479% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3268 | 3232 | -13% | -40% | 3131 | -25% | -56% | 2761 | -37% | -62% | 19% of 3239 | +106% |
| yes | 2183 | 2178 | -10% | -1% | 2134 | -15% | -3% | 1973 | -19% | -6% | 11% of 2178 | +42735% |
