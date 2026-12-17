# Coin tracker

Updated 2026-12-17 14:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12518 (each once, at first sight)
- Scam filter: 8912 pass, 3606 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3719 | 3714 | -16% | -3% | 3701 | -26% | -13% | 3610 | -30% | -22% | 18% of 3714 | +24674% |
| soltracker | 7793 | 7757 | -18% | -51% | 7682 | -30% | -61% | 7273 | -35% | -65% | 16% of 7764 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12518 | 12473 | -16% | -36% | 12387 | -28% | -55% | 11891 | -33% | -61% | 18% of 12484 | +7443% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3606 | 3589 | -11% | -26% | 3561 | -38% | -60% | 3375 | -40% | -64% | 23% of 3593 | +25677% |
| pass | 8912 | 8884 | -19% | -39% | 8826 | -24% | -54% | 8516 | -30% | -59% | 16% of 8891 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9024 | 8986 | -19% | -51% | 8909 | -31% | -61% | 8479 | -37% | -65% | 17% of 8994 | +103% |
| yes | 3494 | 3487 | -9% | -1% | 3478 | -21% | -5% | 3412 | -25% | -12% | 22% of 3490 | +26248% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8773 | 8733 | -17% | -47% | 8660 | -29% | -59% | 8255 | -35% | -63% | 18% of 8744 | +103% |
| yes | 3719 | 3714 | -16% | -3% | 3701 | -26% | -13% | 3610 | -30% | -22% | 18% of 3714 | +24674% |
