# Coin tracker

Updated 2026-12-17 14:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12503 (each once, at first sight)
- Scam filter: 8904 pass, 3599 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3718 | 3711 | -15% | -3% | 3700 | -26% | -13% | 3607 | -30% | -22% | 19% of 3711 | +24680% |
| soltracker | 7779 | 7749 | -18% | -51% | 7673 | -30% | -61% | 7273 | -35% | -65% | 16% of 7756 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12503 | 12462 | -16% | -36% | 12377 | -28% | -55% | 11888 | -33% | -61% | 18% of 12473 | +7449% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3599 | 3586 | -11% | -25% | 3557 | -38% | -60% | 3375 | -40% | -64% | 23% of 3590 | +25706% |
| pass | 8904 | 8876 | -19% | -39% | 8820 | -24% | -54% | 8513 | -30% | -59% | 16% of 8883 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9010 | 8977 | -19% | -51% | 8900 | -31% | -61% | 8477 | -37% | -65% | 17% of 8985 | +103% |
| yes | 3493 | 3485 | -9% | -1% | 3477 | -21% | -5% | 3411 | -25% | -12% | 22% of 3488 | +26256% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8759 | 8725 | -17% | -47% | 8651 | -29% | -59% | 8255 | -35% | -63% | 18% of 8736 | +103% |
| yes | 3718 | 3711 | -15% | -3% | 3700 | -26% | -13% | 3607 | -30% | -22% | 19% of 3711 | +24680% |
