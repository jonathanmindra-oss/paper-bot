# Coin tracker

Updated 2026-12-05 12:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5283 (each once, at first sight)
- Scam filter: 3829 pass, 1454 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 877 | 869 | -6% | -7% | 844 | -32% | -30% | 724 | -42% | -52% | 34% of 873 | +67% |
| jup_trend | 2132 | 2130 | -10% | -1% | 2106 | -16% | -3% | 1930 | -18% | -6% | 11% of 2130 | +43302% |
| soltracker | 2406 | 2385 | -14% | -50% | 2326 | -24% | -59% | 1988 | -37% | -64% | 14% of 2388 | +121% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5283 | 5252 | -11% | -9% | 5145 | -21% | -35% | 4521 | -29% | -49% | 16% of 5259 | +17781% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1454 | 1445 | -5% | -2% | 1428 | -27% | -15% | 1279 | -30% | -27% | 17% of 1446 | +63841% |
| pass | 3829 | 3807 | -14% | -15% | 3717 | -19% | -41% | 3242 | -29% | -52% | 15% of 3813 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3029 | 3006 | -15% | -47% | 2931 | -27% | -59% | 2497 | -39% | -64% | 16% of 3010 | +109% |
| yes | 2254 | 2246 | -7% | -0% | 2214 | -13% | -3% | 2024 | -17% | -5% | 15% of 2249 | +41192% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3137 | 3108 | -12% | -40% | 3025 | -25% | -56% | 2577 | -37% | -62% | 19% of 3115 | +107% |
| yes | 2132 | 2130 | -10% | -1% | 2106 | -16% | -3% | 1930 | -18% | -6% | 11% of 2130 | +43302% |
