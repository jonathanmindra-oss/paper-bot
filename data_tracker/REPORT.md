# Coin tracker

Updated 2026-12-05 18:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5479 (each once, at first sight)
- Scam filter: 3963 pass, 1516 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 919 | 898 | -7% | -7% | 873 | -31% | -28% | 797 | -41% | -51% | 34% of 902 | +65% |
| jup_trend | 2184 | 2179 | -10% | -1% | 2134 | -15% | -3% | 1973 | -19% | -6% | 11% of 2179 | +42735% |
| soltracker | 2513 | 2485 | -14% | -50% | 2404 | -24% | -59% | 2106 | -37% | -64% | 14% of 2488 | +121% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5479 | 5426 | -12% | -9% | 5279 | -21% | -35% | 4748 | -29% | -50% | 15% of 5433 | +17332% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1516 | 1503 | -5% | -2% | 1454 | -28% | -15% | 1335 | -30% | -31% | 17% of 1504 | +62701% |
| pass | 3963 | 3923 | -14% | -16% | 3825 | -18% | -41% | 3413 | -29% | -52% | 15% of 3929 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3167 | 3125 | -15% | -48% | 3026 | -27% | -59% | 2665 | -39% | -64% | 16% of 3129 | +109% |
| yes | 2312 | 2301 | -7% | -0% | 2253 | -13% | -3% | 2083 | -17% | -6% | 15% of 2304 | +40479% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3281 | 3233 | -13% | -40% | 3131 | -25% | -56% | 2761 | -37% | -62% | 19% of 3240 | +106% |
| yes | 2184 | 2179 | -10% | -1% | 2134 | -15% | -3% | 1973 | -19% | -6% | 11% of 2179 | +42735% |
