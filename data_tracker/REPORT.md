# Coin tracker

Updated 2026-12-06 02:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5700 (each once, at first sight)
- Scam filter: 4127 pass, 1573 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 976 | 962 | -8% | -8% | 928 | -32% | -29% | 832 | -40% | -50% | 34% of 966 | +65% |
| jup_trend | 2234 | 2230 | -10% | -1% | 2198 | -16% | -3% | 2076 | -19% | -6% | 11% of 2230 | +41492% |
| soltracker | 2632 | 2614 | -15% | -49% | 2531 | -25% | -59% | 2268 | -38% | -64% | 14% of 2617 | +119% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5700 | 5664 | -12% | -10% | 5520 | -21% | -36% | 5046 | -30% | -51% | 16% of 5671 | +16578% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1573 | 1558 | -6% | -2% | 1521 | -28% | -16% | 1407 | -29% | -31% | 17% of 1559 | +59943% |
| pass | 4127 | 4106 | -15% | -17% | 3999 | -19% | -42% | 3639 | -30% | -52% | 16% of 4112 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3327 | 3301 | -16% | -47% | 3197 | -27% | -59% | 2861 | -39% | -64% | 17% of 3305 | +107% |
| yes | 2373 | 2363 | -7% | -0% | 2323 | -13% | -3% | 2185 | -17% | -6% | 15% of 2366 | +39261% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3452 | 3420 | -13% | -40% | 3308 | -25% | -56% | 2956 | -37% | -62% | 19% of 3427 | +105% |
| yes | 2234 | 2230 | -10% | -1% | 2198 | -16% | -3% | 2076 | -19% | -6% | 11% of 2230 | +41492% |
