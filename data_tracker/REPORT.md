# Coin tracker

Updated 2026-12-05 05:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5137 (each once, at first sight)
- Scam filter: 3711 pass, 1426 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 846 | 841 | -6% | -7% | 822 | -32% | -33% | 674 | -43% | -58% | 34% of 845 | +68% |
| jup_trend | 2099 | 2092 | -10% | -1% | 2063 | -15% | -3% | 1905 | -18% | -5% | 11% of 2092 | +44203% |
| soltracker | 2323 | 2309 | -13% | -50% | 2221 | -23% | -59% | 1874 | -36% | -64% | 14% of 2312 | +123% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5137 | 5111 | -11% | -9% | 4977 | -20% | -34% | 4333 | -28% | -49% | 16% of 5118 | +18379% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1426 | 1423 | -5% | -2% | 1396 | -27% | -13% | 1234 | -29% | -25% | 17% of 1424 | +65301% |
| pass | 3711 | 3688 | -14% | -15% | 3581 | -18% | -40% | 3099 | -28% | -51% | 15% of 3694 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2930 | 2911 | -15% | -48% | 2804 | -26% | -59% | 2352 | -39% | -64% | 16% of 2915 | +111% |
| yes | 2207 | 2200 | -7% | -0% | 2173 | -13% | -3% | 1981 | -16% | -5% | 15% of 2203 | +41967% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3024 | 3005 | -12% | -40% | 2900 | -24% | -56% | 2414 | -37% | -62% | 19% of 3012 | +109% |
| yes | 2099 | 2092 | -10% | -1% | 2063 | -15% | -3% | 1905 | -18% | -5% | 11% of 2092 | +44203% |
