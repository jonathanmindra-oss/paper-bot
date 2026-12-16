# Coin tracker

Updated 2026-12-16 20:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12081 (each once, at first sight)
- Scam filter: 8632 pass, 3449 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3640 | 3634 | -15% | -3% | 3609 | -25% | -12% | 3513 | -30% | -21% | 18% of 3634 | +25301% |
| soltracker | 7430 | 7398 | -18% | -51% | 7273 | -29% | -61% | 6928 | -36% | -65% | 16% of 7404 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12081 | 12039 | -16% | -35% | 11890 | -28% | -55% | 11454 | -34% | -60% | 18% of 12049 | +7750% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3449 | 3436 | -11% | -22% | 3375 | -38% | -59% | 3222 | -40% | -64% | 23% of 3439 | +27085% |
| pass | 8632 | 8603 | -19% | -38% | 8515 | -23% | -54% | 8232 | -31% | -59% | 16% of 8610 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8643 | 8608 | -19% | -51% | 8478 | -31% | -61% | 8112 | -37% | -65% | 17% of 8615 | +104% |
| yes | 3438 | 3431 | -9% | -1% | 3412 | -20% | -5% | 3342 | -25% | -11% | 21% of 3434 | +26754% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8415 | 8379 | -17% | -47% | 8255 | -29% | -59% | 7915 | -36% | -63% | 19% of 8389 | +103% |
| yes | 3640 | 3634 | -15% | -3% | 3609 | -25% | -12% | 3513 | -30% | -21% | 18% of 3634 | +25301% |
