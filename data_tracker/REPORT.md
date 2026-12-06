# Coin tracker

Updated 2026-12-06 01:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5686 (each once, at first sight)
- Scam filter: 4119 pass, 1567 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 972 | 958 | -8% | -7% | 927 | -32% | -29% | 831 | -40% | -50% | 34% of 962 | +65% |
| jup_trend | 2233 | 2227 | -10% | -1% | 2197 | -16% | -3% | 2074 | -19% | -6% | 11% of 2227 | +41511% |
| soltracker | 2623 | 2604 | -15% | -49% | 2531 | -25% | -59% | 2259 | -38% | -64% | 14% of 2607 | +119% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5686 | 5648 | -12% | -10% | 5518 | -21% | -36% | 5034 | -30% | -50% | 16% of 5655 | +16584% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1567 | 1557 | -6% | -2% | 1521 | -28% | -16% | 1406 | -30% | -31% | 17% of 1558 | +59943% |
| pass | 4119 | 4091 | -15% | -17% | 3997 | -19% | -42% | 3628 | -30% | -52% | 16% of 4097 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3315 | 3289 | -16% | -47% | 3196 | -27% | -59% | 2851 | -39% | -64% | 17% of 3293 | +107% |
| yes | 2371 | 2359 | -7% | -0% | 2322 | -13% | -3% | 2183 | -17% | -6% | 15% of 2362 | +39278% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3439 | 3407 | -13% | -40% | 3307 | -25% | -56% | 2946 | -37% | -62% | 19% of 3414 | +105% |
| yes | 2233 | 2227 | -10% | -1% | 2197 | -16% | -3% | 2074 | -19% | -6% | 11% of 2227 | +41511% |
