# Coin tracker

Updated 2026-12-17 18:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12636 (each once, at first sight)
- Scam filter: 8991 pass, 3645 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3743 | 3735 | -16% | -3% | 3710 | -26% | -13% | 3630 | -30% | -22% | 19% of 3735 | +24614% |
| soltracker | 7888 | 7854 | -18% | -51% | 7745 | -30% | -61% | 7381 | -36% | -65% | 16% of 7861 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12636 | 12590 | -17% | -37% | 12457 | -28% | -55% | 12019 | -34% | -61% | 18% of 12601 | +7401% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3645 | 3631 | -11% | -26% | 3584 | -38% | -60% | 3424 | -41% | -64% | 23% of 3635 | +25506% |
| pass | 8991 | 8959 | -19% | -39% | 8873 | -24% | -54% | 8595 | -31% | -59% | 16% of 8966 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9126 | 9088 | -19% | -51% | 8973 | -31% | -61% | 8591 | -37% | -65% | 17% of 9096 | +104% |
| yes | 3510 | 3502 | -9% | -1% | 3484 | -21% | -5% | 3428 | -25% | -12% | 22% of 3505 | +26203% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8867 | 8829 | -17% | -47% | 8721 | -29% | -59% | 8363 | -35% | -63% | 18% of 8840 | +104% |
| yes | 3743 | 3735 | -16% | -3% | 3710 | -26% | -13% | 3630 | -30% | -22% | 19% of 3735 | +24614% |
