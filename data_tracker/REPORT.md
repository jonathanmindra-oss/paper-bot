# Coin tracker

Updated 2026-12-17 21:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12713 (each once, at first sight)
- Scam filter: 9049 pass, 3664 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3764 | 3756 | -16% | -3% | 3723 | -26% | -13% | 3650 | -30% | -23% | 19% of 3756 | +24528% |
| soltracker | 7944 | 7922 | -18% | -51% | 7798 | -30% | -61% | 7451 | -36% | -65% | 16% of 7929 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12713 | 12679 | -17% | -37% | 12523 | -28% | -55% | 12108 | -34% | -61% | 18% of 12690 | +7363% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3664 | 3654 | -11% | -27% | 3608 | -38% | -60% | 3455 | -41% | -64% | 23% of 3658 | +25338% |
| pass | 9049 | 9025 | -19% | -39% | 8915 | -24% | -54% | 8653 | -31% | -60% | 16% of 9032 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9189 | 9163 | -19% | -51% | 9030 | -31% | -61% | 8666 | -37% | -65% | 17% of 9171 | +104% |
| yes | 3524 | 3516 | -10% | -1% | 3493 | -21% | -6% | 3442 | -25% | -12% | 22% of 3519 | +26135% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8923 | 8897 | -17% | -48% | 8774 | -29% | -59% | 8432 | -35% | -63% | 18% of 8908 | +104% |
| yes | 3764 | 3756 | -16% | -3% | 3723 | -26% | -13% | 3650 | -30% | -23% | 19% of 3756 | +24528% |
