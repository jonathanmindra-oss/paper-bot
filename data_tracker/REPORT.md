# Coin tracker

Updated 2026-12-16 22:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12130 (each once, at first sight)
- Scam filter: 8665 pass, 3465 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3651 | 3646 | -15% | -3% | 3614 | -25% | -12% | 3529 | -30% | -21% | 18% of 3646 | +25266% |
| soltracker | 7468 | 7433 | -18% | -51% | 7310 | -29% | -61% | 6953 | -36% | -65% | 16% of 7439 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12130 | 12086 | -16% | -36% | 11932 | -28% | -55% | 11494 | -34% | -60% | 18% of 12096 | +7723% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3465 | 3450 | -11% | -22% | 3393 | -39% | -59% | 3237 | -40% | -64% | 23% of 3453 | +26942% |
| pass | 8665 | 8636 | -19% | -39% | 8539 | -23% | -54% | 8257 | -31% | -59% | 16% of 8643 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8684 | 8647 | -19% | -51% | 8516 | -31% | -61% | 8140 | -37% | -65% | 17% of 8654 | +103% |
| yes | 3446 | 3439 | -9% | -1% | 3416 | -20% | -5% | 3354 | -25% | -11% | 21% of 3442 | +26723% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8453 | 8414 | -17% | -47% | 8292 | -29% | -59% | 7939 | -35% | -63% | 19% of 8424 | +103% |
| yes | 3651 | 3646 | -15% | -3% | 3614 | -25% | -12% | 3529 | -30% | -21% | 18% of 3646 | +25266% |
