# Coin tracker

Updated 2026-12-07 10:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6577 (each once, at first sight)
- Scam filter: 4782 pass, 1795 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1227 | 1211 | -9% | -6% | 1149 | -34% | -34% | 1031 | -40% | -49% | 36% of 1215 | +67% |
| jup_trend | 2413 | 2407 | -11% | -1% | 2389 | -16% | -3% | 2265 | -20% | -7% | 12% of 2407 | +38182% |
| soltracker | 3102 | 3097 | -15% | -49% | 3027 | -28% | -60% | 2744 | -39% | -64% | 15% of 3100 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6577 | 6550 | -12% | -12% | 6402 | -24% | -41% | 5891 | -31% | -52% | 18% of 6557 | +14307% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1795 | 1788 | -5% | -2% | 1766 | -31% | -25% | 1633 | -32% | -39% | 20% of 1789 | +51650% |
| pass | 4782 | 4762 | -15% | -19% | 4636 | -21% | -45% | 4258 | -31% | -53% | 17% of 4768 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3988 | 3974 | -16% | -47% | 3863 | -29% | -59% | 3476 | -40% | -64% | 17% of 3978 | +105% |
| yes | 2589 | 2576 | -7% | -0% | 2539 | -15% | -3% | 2415 | -19% | -6% | 18% of 2579 | +35927% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4150 | 4129 | -13% | -39% | 3999 | -28% | -56% | 3612 | -38% | -61% | 21% of 4136 | +102% |
| yes | 2413 | 2407 | -11% | -1% | 2389 | -16% | -3% | 2265 | -20% | -7% | 12% of 2407 | +38182% |
