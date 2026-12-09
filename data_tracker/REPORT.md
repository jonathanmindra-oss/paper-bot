# Coin tracker

Updated 2026-12-09 04:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7554 (each once, at first sight)
- Scam filter: 5534 pass, 2020 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2679 | 2675 | -12% | -1% | 2642 | -19% | -5% | 2545 | -22% | -9% | 14% of 2675 | +34532% |
| soltracker | 3814 | 3795 | -17% | -48% | 3676 | -29% | -59% | 3379 | -39% | -64% | 15% of 3798 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7554 | 7528 | -14% | -18% | 7378 | -25% | -45% | 6988 | -32% | -53% | 18% of 7535 | +12425% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2020 | 2013 | -7% | -3% | 1965 | -32% | -31% | 1885 | -32% | -49% | 21% of 2014 | +46431% |
| pass | 5534 | 5515 | -17% | -25% | 5413 | -23% | -47% | 5103 | -32% | -54% | 16% of 5521 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4786 | 4765 | -18% | -47% | 4637 | -30% | -59% | 4319 | -39% | -63% | 17% of 4769 | +100% |
| yes | 2768 | 2763 | -8% | -0% | 2741 | -17% | -3% | 2669 | -21% | -7% | 19% of 2766 | +33285% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4861 | 4839 | -15% | -39% | 4722 | -29% | -56% | 4429 | -38% | -61% | 20% of 4846 | +98% |
| yes | 2679 | 2675 | -12% | -1% | 2642 | -19% | -5% | 2545 | -22% | -9% | 14% of 2675 | +34532% |
