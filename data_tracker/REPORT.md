# Coin tracker

Updated 2026-12-06 00:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5655 (each once, at first sight)
- Scam filter: 4097 pass, 1558 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 962 | 947 | -8% | -7% | 915 | -32% | -29% | 826 | -40% | -50% | 34% of 951 | +65% |
| jup_trend | 2227 | 2222 | -10% | -1% | 2184 | -15% | -3% | 2067 | -20% | -6% | 11% of 2222 | +41758% |
| soltracker | 2607 | 2588 | -15% | -49% | 2511 | -25% | -59% | 2232 | -37% | -64% | 14% of 2591 | +120% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5655 | 5616 | -12% | -10% | 5473 | -21% | -36% | 4996 | -30% | -50% | 16% of 5623 | +16720% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1558 | 1548 | -6% | -2% | 1515 | -28% | -16% | 1399 | -29% | -31% | 17% of 1549 | +60180% |
| pass | 4097 | 4068 | -15% | -16% | 3958 | -19% | -42% | 3597 | -30% | -52% | 16% of 4074 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3293 | 3264 | -16% | -47% | 3164 | -27% | -59% | 2819 | -39% | -64% | 16% of 3268 | +108% |
| yes | 2362 | 2352 | -7% | -0% | 2309 | -13% | -3% | 2177 | -18% | -6% | 15% of 2355 | +39499% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3414 | 3380 | -13% | -40% | 3275 | -25% | -56% | 2915 | -37% | -62% | 19% of 3387 | +105% |
| yes | 2227 | 2222 | -10% | -1% | 2184 | -15% | -3% | 2067 | -20% | -6% | 11% of 2222 | +41758% |
