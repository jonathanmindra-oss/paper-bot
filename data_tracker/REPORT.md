# Coin tracker

Updated 2026-12-06 01:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5684 (each once, at first sight)
- Scam filter: 4118 pass, 1566 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 971 | 956 | -8% | -7% | 920 | -32% | -29% | 830 | -40% | -50% | 34% of 960 | +65% |
| jup_trend | 2232 | 2227 | -10% | -1% | 2192 | -15% | -3% | 2073 | -19% | -6% | 11% of 2227 | +41605% |
| soltracker | 2623 | 2604 | -15% | -49% | 2523 | -25% | -59% | 2259 | -38% | -64% | 14% of 2607 | +119% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5684 | 5646 | -12% | -10% | 5498 | -21% | -36% | 5032 | -30% | -50% | 16% of 5653 | +16645% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1566 | 1556 | -6% | -2% | 1519 | -28% | -16% | 1406 | -30% | -31% | 17% of 1557 | +60022% |
| pass | 4118 | 4090 | -15% | -17% | 3979 | -19% | -42% | 3626 | -30% | -52% | 16% of 4096 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3315 | 3288 | -16% | -47% | 3183 | -27% | -59% | 2850 | -39% | -64% | 17% of 3292 | +107% |
| yes | 2369 | 2358 | -7% | -0% | 2315 | -13% | -3% | 2182 | -17% | -6% | 15% of 2361 | +39397% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3438 | 3405 | -13% | -40% | 3292 | -25% | -56% | 2945 | -37% | -62% | 19% of 3412 | +105% |
| yes | 2232 | 2227 | -10% | -1% | 2192 | -15% | -3% | 2073 | -19% | -6% | 11% of 2227 | +41605% |
