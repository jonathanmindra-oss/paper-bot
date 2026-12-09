# Coin tracker

Updated 2026-12-09 03:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7518 (each once, at first sight)
- Scam filter: 5511 pass, 2007 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2673 | 2669 | -12% | -1% | 2631 | -19% | -5% | 2536 | -22% | -9% | 14% of 2669 | +34676% |
| soltracker | 3782 | 3763 | -17% | -48% | 3641 | -30% | -59% | 3356 | -39% | -63% | 15% of 3766 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7518 | 7491 | -14% | -18% | 7332 | -25% | -45% | 6957 | -32% | -53% | 18% of 7498 | +12502% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2007 | 1999 | -7% | -3% | 1958 | -32% | -31% | 1874 | -32% | -48% | 21% of 2000 | +46597% |
| pass | 5511 | 5492 | -17% | -24% | 5374 | -23% | -47% | 5083 | -32% | -54% | 16% of 5498 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4753 | 4732 | -18% | -47% | 4600 | -30% | -59% | 4292 | -39% | -63% | 17% of 4736 | +99% |
| yes | 2765 | 2759 | -8% | -0% | 2732 | -17% | -3% | 2665 | -21% | -7% | 19% of 2762 | +33394% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4831 | 4808 | -15% | -39% | 4687 | -29% | -55% | 4407 | -38% | -61% | 20% of 4815 | +97% |
| yes | 2673 | 2669 | -12% | -1% | 2631 | -19% | -5% | 2536 | -22% | -9% | 14% of 2669 | +34676% |
