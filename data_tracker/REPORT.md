# Coin tracker

Updated 2026-12-16 18:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12028 (each once, at first sight)
- Scam filter: 8600 pass, 3428 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3631 | 3623 | -15% | -3% | 3598 | -25% | -12% | 3501 | -29% | -20% | 18% of 3623 | +25378% |
| soltracker | 7385 | 7347 | -18% | -51% | 7233 | -29% | -61% | 6870 | -38% | -65% | 16% of 7353 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12028 | 11978 | -16% | -35% | 11839 | -28% | -55% | 11386 | -34% | -60% | 18% of 11988 | +7783% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3428 | 3410 | -10% | -22% | 3360 | -38% | -59% | 3203 | -40% | -64% | 23% of 3413 | +27206% |
| pass | 8600 | 8568 | -19% | -38% | 8479 | -23% | -54% | 8183 | -32% | -59% | 16% of 8575 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8596 | 8556 | -19% | -51% | 8435 | -30% | -61% | 8048 | -38% | -65% | 17% of 8563 | +104% |
| yes | 3432 | 3422 | -9% | -1% | 3404 | -20% | -5% | 3338 | -25% | -11% | 21% of 3425 | +26817% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8371 | 8329 | -17% | -47% | 8215 | -28% | -59% | 7859 | -37% | -63% | 19% of 8339 | +104% |
| yes | 3631 | 3623 | -15% | -3% | 3598 | -25% | -12% | 3501 | -29% | -20% | 18% of 3623 | +25378% |
