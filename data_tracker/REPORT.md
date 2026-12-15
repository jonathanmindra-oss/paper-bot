# Coin tracker

Updated 2026-12-15 03:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11053 (each once, at first sight)
- Scam filter: 7986 pass, 3067 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3436 | 3434 | -14% | -2% | 3404 | -24% | -10% | 3315 | -28% | -18% | 18% of 3434 | +26820% |
| soltracker | 6597 | 6566 | -19% | -51% | 6458 | -31% | -61% | 6104 | -37% | -65% | 16% of 6570 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11053 | 11016 | -16% | -33% | 10878 | -28% | -54% | 10438 | -34% | -60% | 18% of 11024 | +8460% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3067 | 3059 | -11% | -16% | 3013 | -37% | -57% | 2843 | -39% | -63% | 23% of 3060 | +30325% |
| pass | 7986 | 7957 | -18% | -37% | 7865 | -25% | -53% | 7595 | -32% | -59% | 16% of 7964 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7758 | 7726 | -20% | -50% | 7612 | -32% | -61% | 7236 | -38% | -65% | 17% of 7731 | +101% |
| yes | 3295 | 3290 | -8% | -1% | 3266 | -20% | -5% | 3202 | -24% | -11% | 21% of 3293 | +27947% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7591 | 7556 | -17% | -46% | 7448 | -30% | -58% | 7097 | -36% | -63% | 19% of 7564 | +100% |
| yes | 3436 | 3434 | -14% | -2% | 3404 | -24% | -10% | 3315 | -28% | -18% | 18% of 3434 | +26820% |
