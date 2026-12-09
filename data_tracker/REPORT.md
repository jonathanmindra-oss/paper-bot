# Coin tracker

Updated 2026-12-09 08:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7613 (each once, at first sight)
- Scam filter: 5574 pass, 2039 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2693 | 2691 | -12% | -1% | 2672 | -20% | -5% | 2561 | -22% | -9% | 14% of 2691 | +34146% |
| soltracker | 3859 | 3849 | -17% | -49% | 3780 | -30% | -59% | 3440 | -40% | -63% | 15% of 3852 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7613 | 7597 | -14% | -18% | 7511 | -26% | -46% | 7065 | -32% | -53% | 18% of 7604 | +12206% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2039 | 2033 | -6% | -3% | 2006 | -33% | -34% | 1901 | -32% | -49% | 21% of 2034 | +45484% |
| pass | 5574 | 5564 | -17% | -25% | 5505 | -23% | -48% | 5164 | -32% | -54% | 16% of 5570 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4835 | 4823 | -17% | -47% | 4750 | -31% | -59% | 4383 | -39% | -63% | 17% of 4827 | +99% |
| yes | 2778 | 2774 | -8% | -0% | 2761 | -17% | -3% | 2682 | -21% | -7% | 19% of 2777 | +33044% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4906 | 4892 | -15% | -40% | 4825 | -29% | -56% | 4490 | -38% | -61% | 20% of 4899 | +97% |
| yes | 2693 | 2691 | -12% | -1% | 2672 | -20% | -5% | 2561 | -22% | -9% | 14% of 2691 | +34146% |
