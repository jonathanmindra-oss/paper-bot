# Coin tracker

Updated 2026-12-06 00:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5638 (each once, at first sight)
- Scam filter: 4085 pass, 1553 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 954 | 945 | -8% | -7% | 907 | -32% | -29% | 822 | -40% | -50% | 34% of 949 | +65% |
| jup_trend | 2226 | 2219 | -10% | -1% | 2180 | -15% | -3% | 2063 | -20% | -6% | 11% of 2219 | +41834% |
| soltracker | 2599 | 2575 | -15% | -49% | 2486 | -24% | -59% | 2221 | -38% | -64% | 14% of 2578 | +120% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5638 | 5599 | -12% | -10% | 5437 | -21% | -36% | 4977 | -30% | -50% | 16% of 5606 | +16831% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1553 | 1542 | -6% | -2% | 1504 | -28% | -15% | 1396 | -29% | -31% | 17% of 1543 | +60620% |
| pass | 4085 | 4057 | -14% | -16% | 3933 | -18% | -42% | 3581 | -30% | -52% | 15% of 4063 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3278 | 3251 | -16% | -47% | 3133 | -27% | -59% | 2804 | -39% | -64% | 16% of 3255 | +108% |
| yes | 2360 | 2348 | -7% | -0% | 2304 | -13% | -3% | 2173 | -18% | -6% | 15% of 2351 | +39585% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3398 | 3366 | -13% | -40% | 3243 | -25% | -56% | 2900 | -37% | -62% | 19% of 3373 | +106% |
| yes | 2226 | 2219 | -10% | -1% | 2180 | -15% | -3% | 2063 | -20% | -6% | 11% of 2219 | +41834% |
