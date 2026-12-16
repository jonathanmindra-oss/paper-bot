# Coin tracker

Updated 2026-12-16 17:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11988 (each once, at first sight)
- Scam filter: 8575 pass, 3413 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3623 | 3619 | -15% | -3% | 3594 | -25% | -12% | 3493 | -29% | -20% | 18% of 3619 | +25406% |
| soltracker | 7353 | 7321 | -18% | -51% | 7216 | -29% | -61% | 6840 | -37% | -65% | 16% of 7327 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11988 | 11948 | -16% | -35% | 11818 | -27% | -55% | 11348 | -34% | -60% | 18% of 11958 | +7797% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3413 | 3398 | -10% | -22% | 3348 | -38% | -59% | 3184 | -40% | -64% | 23% of 3401 | +27303% |
| pass | 8575 | 8550 | -19% | -38% | 8470 | -23% | -54% | 8164 | -32% | -59% | 16% of 8557 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8563 | 8530 | -19% | -51% | 8417 | -30% | -61% | 8017 | -38% | -65% | 17% of 8537 | +104% |
| yes | 3425 | 3418 | -9% | -1% | 3401 | -20% | -5% | 3331 | -25% | -11% | 21% of 3421 | +26841% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8339 | 8303 | -17% | -47% | 8198 | -28% | -59% | 7829 | -37% | -63% | 18% of 8313 | +104% |
| yes | 3623 | 3619 | -15% | -3% | 3594 | -25% | -12% | 3493 | -29% | -20% | 18% of 3619 | +25406% |
