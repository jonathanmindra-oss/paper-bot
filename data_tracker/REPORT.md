# Coin tracker

Updated 2026-12-09 10:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7643 (each once, at first sight)
- Scam filter: 5597 pass, 2046 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2696 | 2693 | -12% | -1% | 2675 | -20% | -5% | 2562 | -22% | -9% | 14% of 2693 | +34107% |
| soltracker | 3886 | 3867 | -17% | -49% | 3796 | -30% | -59% | 3454 | -40% | -64% | 15% of 3870 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7643 | 7617 | -14% | -18% | 7529 | -26% | -46% | 7080 | -32% | -53% | 18% of 7624 | +12177% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2046 | 2039 | -6% | -3% | 2013 | -33% | -34% | 1903 | -33% | -50% | 22% of 2040 | +45326% |
| pass | 5597 | 5578 | -17% | -25% | 5516 | -23% | -48% | 5177 | -32% | -54% | 16% of 5584 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4862 | 4842 | -17% | -47% | 4766 | -31% | -59% | 4398 | -39% | -64% | 17% of 4846 | +99% |
| yes | 2781 | 2775 | -8% | -0% | 2763 | -17% | -3% | 2682 | -21% | -7% | 19% of 2778 | +33020% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4933 | 4910 | -15% | -40% | 4840 | -29% | -56% | 4504 | -38% | -61% | 20% of 4917 | +97% |
| yes | 2696 | 2693 | -12% | -1% | 2675 | -20% | -5% | 2562 | -22% | -9% | 14% of 2693 | +34107% |
