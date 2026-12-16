# Coin tracker

Updated 2026-12-16 12:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11838 (each once, at first sight)
- Scam filter: 8480 pass, 3358 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3597 | 3594 | -15% | -3% | 3580 | -25% | -12% | 3471 | -29% | -20% | 18% of 3594 | +25505% |
| soltracker | 7229 | 7208 | -18% | -51% | 7135 | -29% | -61% | 6741 | -37% | -65% | 16% of 7214 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11838 | 11810 | -16% | -35% | 11724 | -27% | -55% | 11227 | -34% | -60% | 18% of 11820 | +7859% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3358 | 3346 | -10% | -21% | 3316 | -38% | -58% | 3134 | -40% | -64% | 23% of 3349 | +27566% |
| pass | 8480 | 8464 | -19% | -38% | 8408 | -23% | -54% | 8093 | -32% | -59% | 16% of 8471 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8432 | 8409 | -19% | -51% | 8333 | -30% | -61% | 7909 | -38% | -65% | 17% of 8416 | +104% |
| yes | 3406 | 3401 | -9% | -1% | 3391 | -20% | -5% | 3318 | -25% | -11% | 21% of 3404 | +26920% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8215 | 8190 | -17% | -47% | 8118 | -28% | -58% | 7730 | -36% | -63% | 18% of 8200 | +104% |
| yes | 3597 | 3594 | -15% | -3% | 3580 | -25% | -12% | 3471 | -29% | -20% | 18% of 3594 | +25505% |
