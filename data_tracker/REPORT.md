# Coin tracker

Updated 2026-12-15 13:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11250 (each once, at first sight)
- Scam filter: 8107 pass, 3143 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3473 | 3470 | -15% | -2% | 3457 | -25% | -10% | 3353 | -29% | -18% | 18% of 3470 | +26410% |
| soltracker | 6758 | 6739 | -19% | -51% | 6646 | -32% | -61% | 6262 | -36% | -65% | 16% of 6743 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11250 | 11224 | -17% | -33% | 11118 | -29% | -54% | 10632 | -33% | -60% | 18% of 11232 | +8279% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3143 | 3134 | -11% | -18% | 3095 | -38% | -57% | 2923 | -39% | -63% | 23% of 3135 | +29524% |
| pass | 8107 | 8090 | -19% | -37% | 8023 | -25% | -54% | 7709 | -31% | -59% | 16% of 8097 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7928 | 7907 | -20% | -51% | 7809 | -33% | -61% | 7403 | -37% | -65% | 17% of 7912 | +100% |
| yes | 3322 | 3317 | -8% | -1% | 3309 | -20% | -5% | 3229 | -24% | -11% | 21% of 3320 | +27585% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7751 | 7728 | -17% | -46% | 7635 | -31% | -58% | 7253 | -35% | -63% | 19% of 7736 | +99% |
| yes | 3473 | 3470 | -15% | -2% | 3457 | -25% | -10% | 3353 | -29% | -18% | 18% of 3470 | +26410% |
