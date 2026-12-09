# Coin tracker

Updated 2026-12-09 09:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7632 (each once, at first sight)
- Scam filter: 5589 pass, 2043 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2695 | 2693 | -12% | -1% | 2674 | -20% | -5% | 2561 | -22% | -9% | 14% of 2693 | +34120% |
| soltracker | 3876 | 3856 | -17% | -49% | 3790 | -30% | -59% | 3444 | -40% | -64% | 15% of 3859 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7632 | 7606 | -14% | -18% | 7523 | -26% | -46% | 7069 | -32% | -53% | 18% of 7613 | +12187% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2043 | 2038 | -6% | -3% | 2012 | -33% | -34% | 1901 | -32% | -49% | 21% of 2039 | +45349% |
| pass | 5589 | 5568 | -17% | -25% | 5511 | -23% | -48% | 5168 | -32% | -54% | 17% of 5574 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4852 | 4831 | -17% | -47% | 4760 | -31% | -59% | 4387 | -39% | -63% | 17% of 4835 | +99% |
| yes | 2780 | 2775 | -8% | -0% | 2763 | -17% | -3% | 2682 | -21% | -7% | 19% of 2778 | +33020% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4923 | 4899 | -15% | -40% | 4835 | -29% | -56% | 4494 | -38% | -61% | 20% of 4906 | +97% |
| yes | 2695 | 2693 | -12% | -1% | 2674 | -20% | -5% | 2561 | -22% | -9% | 14% of 2693 | +34120% |
