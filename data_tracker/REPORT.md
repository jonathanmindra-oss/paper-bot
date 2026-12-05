# Coin tracker

Updated 2026-12-05 18:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5456 (each once, at first sight)
- Scam filter: 3947 pass, 1509 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 911 | 896 | -7% | -7% | 873 | -31% | -28% | 794 | -41% | -52% | 34% of 900 | +65% |
| jup_trend | 2180 | 2177 | -10% | -1% | 2132 | -16% | -3% | 1968 | -19% | -6% | 11% of 2177 | +42775% |
| soltracker | 2501 | 2473 | -14% | -50% | 2393 | -24% | -59% | 2095 | -37% | -64% | 14% of 2476 | +121% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5456 | 5412 | -12% | -9% | 5266 | -21% | -35% | 4729 | -29% | -50% | 16% of 5419 | +17374% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1509 | 1500 | -5% | -2% | 1448 | -27% | -15% | 1328 | -29% | -31% | 17% of 1501 | +62961% |
| pass | 3947 | 3912 | -14% | -15% | 3818 | -18% | -41% | 3401 | -29% | -52% | 15% of 3918 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3149 | 3112 | -15% | -48% | 3015 | -27% | -59% | 2652 | -39% | -64% | 16% of 3116 | +109% |
| yes | 2307 | 2300 | -7% | -0% | 2251 | -13% | -3% | 2077 | -17% | -6% | 15% of 2303 | +40515% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3262 | 3221 | -13% | -40% | 3120 | -25% | -56% | 2747 | -37% | -62% | 19% of 3228 | +106% |
| yes | 2180 | 2177 | -10% | -1% | 2132 | -16% | -3% | 1968 | -19% | -6% | 11% of 2177 | +42775% |
