# Coin tracker

Updated 2026-12-17 19:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12654 (each once, at first sight)
- Scam filter: 9004 pass, 3650 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3750 | 3739 | -16% | -3% | 3711 | -26% | -13% | 3633 | -30% | -22% | 19% of 3739 | +24607% |
| soltracker | 7899 | 7869 | -18% | -51% | 7751 | -30% | -61% | 7400 | -36% | -65% | 16% of 7876 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12654 | 12609 | -17% | -37% | 12464 | -28% | -55% | 12040 | -34% | -61% | 18% of 12620 | +7397% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3650 | 3636 | -11% | -27% | 3586 | -38% | -60% | 3436 | -41% | -64% | 23% of 3640 | +25492% |
| pass | 9004 | 8973 | -19% | -39% | 8878 | -24% | -54% | 8604 | -31% | -59% | 16% of 8980 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9139 | 9105 | -19% | -51% | 8979 | -31% | -61% | 8610 | -37% | -65% | 17% of 9113 | +104% |
| yes | 3515 | 3504 | -9% | -1% | 3485 | -21% | -5% | 3430 | -25% | -12% | 22% of 3507 | +26195% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8878 | 8844 | -17% | -48% | 8727 | -29% | -59% | 8381 | -35% | -63% | 18% of 8855 | +104% |
| yes | 3750 | 3739 | -16% | -3% | 3711 | -26% | -13% | 3633 | -30% | -22% | 19% of 3739 | +24607% |
