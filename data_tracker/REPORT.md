# Coin tracker

Updated 2026-12-15 04:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11083 (each once, at first sight)
- Scam filter: 8001 pass, 3082 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3442 | 3439 | -14% | -2% | 3413 | -24% | -10% | 3319 | -28% | -18% | 18% of 3439 | +26749% |
| soltracker | 6621 | 6602 | -19% | -51% | 6485 | -31% | -60% | 6118 | -37% | -65% | 16% of 6606 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11083 | 11057 | -16% | -33% | 10914 | -28% | -54% | 10456 | -34% | -60% | 18% of 11065 | +8432% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3082 | 3073 | -11% | -17% | 3025 | -37% | -57% | 2850 | -39% | -63% | 23% of 3074 | +30206% |
| pass | 8001 | 7984 | -18% | -37% | 7889 | -25% | -54% | 7606 | -32% | -59% | 16% of 7991 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7781 | 7762 | -20% | -51% | 7642 | -32% | -61% | 7250 | -38% | -65% | 17% of 7767 | +101% |
| yes | 3302 | 3295 | -8% | -1% | 3272 | -20% | -5% | 3206 | -24% | -11% | 21% of 3298 | +27896% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7615 | 7592 | -17% | -46% | 7475 | -30% | -58% | 7111 | -36% | -63% | 19% of 7600 | +100% |
| yes | 3442 | 3439 | -14% | -2% | 3413 | -24% | -10% | 3319 | -28% | -18% | 18% of 3439 | +26749% |
