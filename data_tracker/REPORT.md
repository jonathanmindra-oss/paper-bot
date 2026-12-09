# Coin tracker

Updated 2026-12-09 02:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7500 (each once, at first sight)
- Scam filter: 5500 pass, 2000 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2671 | 2665 | -12% | -1% | 2629 | -19% | -5% | 2532 | -22% | -9% | 14% of 2665 | +34703% |
| soltracker | 3766 | 3744 | -17% | -48% | 3629 | -29% | -59% | 3346 | -39% | -64% | 15% of 3747 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7500 | 7468 | -14% | -18% | 7318 | -25% | -45% | 6943 | -32% | -53% | 18% of 7475 | +12526% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2000 | 1990 | -7% | -3% | 1955 | -32% | -31% | 1872 | -32% | -48% | 21% of 1991 | +46668% |
| pass | 5500 | 5478 | -17% | -24% | 5363 | -23% | -47% | 5071 | -32% | -54% | 16% of 5484 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4737 | 4712 | -18% | -47% | 4588 | -30% | -58% | 4281 | -39% | -63% | 17% of 4716 | +100% |
| yes | 2763 | 2756 | -8% | -0% | 2730 | -17% | -3% | 2662 | -21% | -7% | 19% of 2759 | +33418% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4815 | 4789 | -15% | -39% | 4675 | -29% | -55% | 4397 | -38% | -61% | 20% of 4796 | +97% |
| yes | 2671 | 2665 | -12% | -1% | 2629 | -19% | -5% | 2532 | -22% | -9% | 14% of 2665 | +34703% |
