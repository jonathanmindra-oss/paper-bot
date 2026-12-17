# Coin tracker

Updated 2026-12-17 09:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12405 (each once, at first sight)
- Scam filter: 8839 pass, 3566 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3703 | 3700 | -15% | -3% | 3685 | -26% | -13% | 3589 | -30% | -21% | 19% of 3700 | +24781% |
| soltracker | 7695 | 7671 | -18% | -51% | 7588 | -30% | -61% | 7180 | -35% | -65% | 16% of 7677 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12405 | 12375 | -16% | -36% | 12279 | -28% | -55% | 11778 | -33% | -61% | 18% of 12385 | +7508% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3566 | 3557 | -11% | -25% | 3520 | -38% | -60% | 3333 | -40% | -64% | 23% of 3560 | +25975% |
| pass | 8839 | 8818 | -19% | -39% | 8759 | -24% | -54% | 8445 | -30% | -59% | 16% of 8825 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8923 | 8898 | -19% | -51% | 8813 | -31% | -61% | 8380 | -36% | -65% | 17% of 8905 | +103% |
| yes | 3482 | 3477 | -9% | -1% | 3466 | -21% | -5% | 3398 | -25% | -12% | 22% of 3480 | +26339% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8676 | 8649 | -17% | -47% | 8568 | -29% | -59% | 8163 | -34% | -63% | 18% of 8659 | +103% |
| yes | 3703 | 3700 | -15% | -3% | 3685 | -26% | -13% | 3589 | -30% | -21% | 19% of 3700 | +24781% |
