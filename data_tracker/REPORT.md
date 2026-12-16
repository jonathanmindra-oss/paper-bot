# Coin tracker

Updated 2026-12-16 23:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12196 (each once, at first sight)
- Scam filter: 8705 pass, 3491 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3665 | 3658 | -15% | -3% | 3625 | -26% | -12% | 3547 | -30% | -21% | 18% of 3658 | +25189% |
| soltracker | 7521 | 7484 | -18% | -51% | 7349 | -30% | -61% | 7012 | -36% | -65% | 16% of 7490 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12196 | 12149 | -16% | -36% | 11982 | -28% | -55% | 11568 | -34% | -60% | 18% of 12159 | +7691% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3491 | 3475 | -10% | -23% | 3410 | -39% | -59% | 3266 | -40% | -64% | 23% of 3478 | +26808% |
| pass | 8705 | 8674 | -19% | -39% | 8572 | -24% | -54% | 8302 | -31% | -59% | 16% of 8681 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8745 | 8704 | -19% | -51% | 8559 | -31% | -61% | 8201 | -37% | -65% | 17% of 8711 | +103% |
| yes | 3451 | 3445 | -9% | -1% | 3423 | -20% | -5% | 3367 | -25% | -12% | 22% of 3448 | +26669% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8505 | 8465 | -17% | -47% | 8331 | -29% | -59% | 7995 | -36% | -63% | 18% of 8475 | +103% |
| yes | 3665 | 3658 | -15% | -3% | 3625 | -26% | -12% | 3547 | -30% | -21% | 18% of 3658 | +25189% |
