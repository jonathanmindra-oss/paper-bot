# Coin tracker

Updated 2026-12-06 03:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5744 (each once, at first sight)
- Scam filter: 4156 pass, 1588 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 992 | 975 | -8% | -7% | 936 | -32% | -29% | 841 | -39% | -49% | 34% of 979 | +65% |
| jup_trend | 2241 | 2237 | -10% | -1% | 2206 | -16% | -3% | 2088 | -20% | -7% | 11% of 2237 | +41342% |
| soltracker | 2654 | 2639 | -15% | -49% | 2557 | -25% | -59% | 2296 | -38% | -64% | 14% of 2642 | +119% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5744 | 5709 | -12% | -10% | 5560 | -21% | -36% | 5094 | -30% | -51% | 16% of 5716 | +16460% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1588 | 1578 | -5% | -2% | 1532 | -28% | -17% | 1420 | -30% | -33% | 17% of 1579 | +59513% |
| pass | 4156 | 4131 | -15% | -17% | 4028 | -19% | -42% | 3674 | -30% | -52% | 16% of 4137 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3359 | 3335 | -16% | -47% | 3226 | -27% | -59% | 2895 | -39% | -64% | 17% of 3339 | +107% |
| yes | 2385 | 2374 | -7% | -0% | 2334 | -13% | -3% | 2199 | -18% | -6% | 15% of 2377 | +39076% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3489 | 3458 | -13% | -40% | 3340 | -25% | -56% | 2992 | -37% | -61% | 19% of 3465 | +104% |
| yes | 2241 | 2237 | -10% | -1% | 2206 | -16% | -3% | 2088 | -20% | -7% | 11% of 2237 | +41342% |
