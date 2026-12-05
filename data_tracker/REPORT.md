# Coin tracker

Updated 2026-12-05 19:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5525 (each once, at first sight)
- Scam filter: 4003 pass, 1522 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 932 | 915 | -7% | -7% | 874 | -31% | -28% | 801 | -41% | -51% | 34% of 919 | +65% |
| jup_trend | 2197 | 2184 | -10% | -1% | 2153 | -15% | -3% | 1983 | -19% | -6% | 11% of 2184 | +42358% |
| soltracker | 2533 | 2510 | -14% | -50% | 2420 | -24% | -59% | 2134 | -38% | -64% | 14% of 2513 | +120% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5525 | 5472 | -12% | -9% | 5315 | -21% | -35% | 4789 | -30% | -50% | 16% of 5479 | +17215% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1522 | 1515 | -5% | -2% | 1468 | -27% | -15% | 1344 | -30% | -32% | 17% of 1516 | +62103% |
| pass | 4003 | 3957 | -14% | -16% | 3847 | -18% | -41% | 3445 | -30% | -52% | 15% of 3963 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3200 | 3163 | -16% | -47% | 3044 | -27% | -59% | 2699 | -39% | -64% | 16% of 3167 | +108% |
| yes | 2325 | 2309 | -7% | -0% | 2271 | -13% | -3% | 2090 | -17% | -6% | 15% of 2312 | +40159% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3314 | 3274 | -13% | -40% | 3148 | -25% | -56% | 2792 | -37% | -62% | 19% of 3281 | +106% |
| yes | 2197 | 2184 | -10% | -1% | 2153 | -15% | -3% | 1983 | -19% | -6% | 11% of 2184 | +42358% |
