# Coin tracker

Updated 2026-12-15 05:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11104 (each once, at first sight)
- Scam filter: 8016 pass, 3088 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3448 | 3442 | -14% | -2% | 3423 | -24% | -10% | 3324 | -28% | -18% | 18% of 3442 | +26671% |
| soltracker | 6637 | 6617 | -19% | -51% | 6522 | -31% | -61% | 6120 | -36% | -65% | 16% of 6621 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11104 | 11075 | -16% | -33% | 10961 | -29% | -54% | 10463 | -33% | -60% | 18% of 11083 | +8396% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3088 | 3081 | -11% | -17% | 3039 | -37% | -57% | 2850 | -39% | -63% | 23% of 3082 | +30067% |
| pass | 8016 | 7994 | -18% | -37% | 7922 | -25% | -54% | 7613 | -31% | -59% | 16% of 8001 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7799 | 7776 | -20% | -51% | 7680 | -32% | -61% | 7253 | -37% | -65% | 17% of 7781 | +101% |
| yes | 3305 | 3299 | -8% | -1% | 3281 | -20% | -5% | 3210 | -24% | -11% | 21% of 3302 | +27819% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7630 | 7607 | -17% | -46% | 7512 | -30% | -58% | 7113 | -35% | -63% | 19% of 7615 | +100% |
| yes | 3448 | 3442 | -14% | -2% | 3423 | -24% | -10% | 3324 | -28% | -18% | 18% of 3442 | +26671% |
