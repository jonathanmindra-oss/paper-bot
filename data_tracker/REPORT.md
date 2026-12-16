# Coin tracker

Updated 2026-12-16 20:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12091 (each once, at first sight)
- Scam filter: 8638 pass, 3453 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3641 | 3634 | -15% | -3% | 3610 | -25% | -12% | 3517 | -30% | -21% | 18% of 3634 | +25294% |
| soltracker | 7439 | 7414 | -18% | -51% | 7273 | -29% | -61% | 6928 | -36% | -65% | 16% of 7420 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12091 | 12055 | -16% | -35% | 11891 | -28% | -55% | 11458 | -34% | -60% | 18% of 12065 | +7749% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3453 | 3443 | -11% | -22% | 3375 | -38% | -59% | 3225 | -40% | -64% | 23% of 3446 | +27085% |
| pass | 8638 | 8612 | -19% | -39% | 8516 | -23% | -54% | 8233 | -31% | -59% | 16% of 8619 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8652 | 8624 | -19% | -51% | 8479 | -31% | -61% | 8112 | -37% | -65% | 17% of 8631 | +104% |
| yes | 3439 | 3431 | -9% | -1% | 3412 | -20% | -5% | 3346 | -25% | -11% | 21% of 3434 | +26754% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8424 | 8395 | -17% | -47% | 8255 | -29% | -59% | 7915 | -36% | -63% | 19% of 8405 | +103% |
| yes | 3641 | 3634 | -15% | -3% | 3610 | -25% | -12% | 3517 | -30% | -21% | 18% of 3634 | +25294% |
