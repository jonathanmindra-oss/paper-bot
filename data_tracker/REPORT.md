# Coin tracker

Updated 2026-12-15 02:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11040 (each once, at first sight)
- Scam filter: 7976 pass, 3064 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3436 | 3429 | -14% | -2% | 3398 | -24% | -10% | 3314 | -28% | -18% | 18% of 3429 | +26867% |
| soltracker | 6584 | 6553 | -19% | -51% | 6444 | -31% | -60% | 6097 | -37% | -65% | 16% of 6557 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11040 | 10998 | -16% | -33% | 10859 | -28% | -54% | 10430 | -34% | -60% | 18% of 11006 | +8474% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3064 | 3053 | -11% | -16% | 3007 | -37% | -57% | 2839 | -39% | -63% | 23% of 3054 | +30386% |
| pass | 7976 | 7945 | -18% | -37% | 7852 | -25% | -53% | 7591 | -32% | -59% | 16% of 7952 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7745 | 7712 | -20% | -50% | 7597 | -32% | -61% | 7229 | -38% | -65% | 17% of 7717 | +101% |
| yes | 3295 | 3286 | -8% | -1% | 3262 | -20% | -5% | 3201 | -24% | -11% | 21% of 3289 | +27981% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7578 | 7543 | -17% | -46% | 7435 | -30% | -58% | 7090 | -36% | -63% | 19% of 7551 | +100% |
| yes | 3436 | 3429 | -14% | -2% | 3398 | -24% | -10% | 3314 | -28% | -18% | 18% of 3429 | +26867% |
