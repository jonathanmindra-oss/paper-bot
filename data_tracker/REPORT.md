# Coin tracker

Updated 2026-12-15 03:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11065 (each once, at first sight)
- Scam filter: 7991 pass, 3074 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3439 | 3436 | -14% | -2% | 3407 | -24% | -10% | 3316 | -28% | -18% | 18% of 3436 | +26796% |
| soltracker | 6606 | 6580 | -19% | -51% | 6475 | -31% | -60% | 6112 | -37% | -65% | 16% of 6584 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11065 | 11032 | -16% | -33% | 10898 | -28% | -54% | 10447 | -34% | -60% | 18% of 11040 | +8444% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3074 | 3063 | -11% | -17% | 3021 | -37% | -57% | 2848 | -39% | -63% | 23% of 3064 | +30245% |
| pass | 7991 | 7969 | -18% | -37% | 7877 | -25% | -53% | 7599 | -32% | -59% | 16% of 7976 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7767 | 7740 | -20% | -51% | 7629 | -32% | -61% | 7244 | -38% | -65% | 17% of 7745 | +101% |
| yes | 3298 | 3292 | -8% | -1% | 3269 | -20% | -5% | 3203 | -24% | -11% | 21% of 3295 | +27921% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7600 | 7570 | -17% | -46% | 7465 | -30% | -58% | 7105 | -36% | -63% | 19% of 7578 | +100% |
| yes | 3439 | 3436 | -14% | -2% | 3407 | -24% | -10% | 3316 | -28% | -18% | 18% of 3436 | +26796% |
