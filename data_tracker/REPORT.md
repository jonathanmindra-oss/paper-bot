# Coin tracker

Updated 2026-12-06 00:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5651 (each once, at first sight)
- Scam filter: 4095 pass, 1556 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 959 | 946 | -8% | -7% | 909 | -32% | -29% | 824 | -40% | -50% | 34% of 950 | +65% |
| jup_trend | 2226 | 2221 | -10% | -1% | 2180 | -15% | -3% | 2065 | -20% | -6% | 11% of 2221 | +41834% |
| soltracker | 2607 | 2588 | -15% | -49% | 2499 | -24% | -59% | 2232 | -37% | -64% | 14% of 2591 | +120% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5651 | 5614 | -12% | -10% | 5452 | -21% | -36% | 4992 | -30% | -50% | 16% of 5621 | +16785% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1556 | 1547 | -6% | -2% | 1508 | -28% | -15% | 1398 | -29% | -31% | 17% of 1548 | +60459% |
| pass | 4095 | 4067 | -14% | -16% | 3944 | -18% | -42% | 3594 | -30% | -52% | 15% of 4073 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3291 | 3264 | -16% | -47% | 3147 | -27% | -59% | 2818 | -39% | -64% | 16% of 3268 | +108% |
| yes | 2360 | 2350 | -7% | -0% | 2305 | -13% | -3% | 2174 | -18% | -6% | 15% of 2353 | +39567% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3411 | 3379 | -13% | -40% | 3258 | -25% | -56% | 2913 | -37% | -62% | 19% of 3386 | +106% |
| yes | 2226 | 2221 | -10% | -1% | 2180 | -15% | -3% | 2065 | -20% | -6% | 11% of 2221 | +41834% |
