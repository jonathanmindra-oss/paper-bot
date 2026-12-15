# Coin tracker

Updated 2026-12-15 04:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11074 (each once, at first sight)
- Scam filter: 7994 pass, 3080 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3440 | 3436 | -14% | -2% | 3409 | -24% | -10% | 3317 | -28% | -18% | 18% of 3436 | +26781% |
| soltracker | 6614 | 6593 | -19% | -51% | 6475 | -31% | -60% | 6117 | -37% | -65% | 16% of 6597 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11074 | 11045 | -16% | -33% | 10900 | -28% | -54% | 10453 | -34% | -60% | 18% of 11053 | +8443% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3080 | 3066 | -11% | -17% | 3021 | -37% | -57% | 2850 | -39% | -63% | 23% of 3067 | +30245% |
| pass | 7994 | 7979 | -18% | -37% | 7879 | -25% | -53% | 7603 | -32% | -59% | 16% of 7986 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7775 | 7753 | -20% | -51% | 7629 | -32% | -61% | 7249 | -38% | -65% | 17% of 7758 | +101% |
| yes | 3299 | 3292 | -8% | -1% | 3271 | -20% | -5% | 3204 | -24% | -11% | 21% of 3295 | +27904% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7608 | 7583 | -17% | -46% | 7465 | -30% | -58% | 7110 | -36% | -63% | 19% of 7591 | +100% |
| yes | 3440 | 3436 | -14% | -2% | 3409 | -24% | -10% | 3317 | -28% | -18% | 18% of 3436 | +26781% |
