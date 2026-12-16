# Coin tracker

Updated 2026-12-16 19:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12065 (each once, at first sight)
- Scam filter: 8619 pass, 3446 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3634 | 3630 | -15% | -3% | 3605 | -25% | -12% | 3505 | -29% | -20% | 18% of 3630 | +25329% |
| soltracker | 7420 | 7379 | -18% | -51% | 7243 | -29% | -61% | 6904 | -36% | -65% | 16% of 7385 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12065 | 12017 | -16% | -35% | 11856 | -28% | -55% | 11424 | -34% | -60% | 18% of 12027 | +7772% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3446 | 3424 | -10% | -22% | 3365 | -38% | -59% | 3217 | -40% | -64% | 23% of 3427 | +27166% |
| pass | 8619 | 8593 | -19% | -38% | 8491 | -23% | -54% | 8207 | -31% | -59% | 16% of 8600 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8631 | 8589 | -19% | -51% | 8446 | -31% | -61% | 8084 | -37% | -65% | 17% of 8596 | +104% |
| yes | 3434 | 3428 | -9% | -1% | 3410 | -20% | -5% | 3340 | -25% | -11% | 21% of 3431 | +26770% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8405 | 8361 | -17% | -47% | 8225 | -29% | -59% | 7893 | -35% | -63% | 19% of 8371 | +103% |
| yes | 3634 | 3630 | -15% | -3% | 3605 | -25% | -12% | 3505 | -29% | -20% | 18% of 3630 | +25329% |
