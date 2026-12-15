# Coin tracker

Updated 2026-12-15 09:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11167 (each once, at first sight)
- Scam filter: 8055 pass, 3112 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3463 | 3460 | -14% | -2% | 3436 | -25% | -10% | 3334 | -29% | -18% | 18% of 3460 | +26571% |
| soltracker | 6685 | 6662 | -19% | -51% | 6582 | -31% | -61% | 6194 | -36% | -65% | 16% of 6666 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11167 | 11137 | -17% | -33% | 11034 | -29% | -54% | 10546 | -33% | -60% | 18% of 11145 | +8341% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3112 | 3103 | -11% | -17% | 3063 | -37% | -57% | 2896 | -39% | -63% | 23% of 3104 | +29832% |
| pass | 8055 | 8034 | -19% | -37% | 7971 | -25% | -54% | 7650 | -31% | -59% | 16% of 8041 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7851 | 7826 | -20% | -51% | 7742 | -32% | -61% | 7331 | -37% | -65% | 17% of 7831 | +100% |
| yes | 3316 | 3311 | -8% | -1% | 3292 | -20% | -5% | 3215 | -24% | -11% | 21% of 3314 | +27727% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7678 | 7651 | -17% | -46% | 7572 | -30% | -58% | 7186 | -35% | -63% | 19% of 7659 | +100% |
| yes | 3463 | 3460 | -14% | -2% | 3436 | -25% | -10% | 3334 | -29% | -18% | 18% of 3460 | +26571% |
