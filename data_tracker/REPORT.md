# Coin tracker

Updated 2026-12-09 08:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7606 (each once, at first sight)
- Scam filter: 5572 pass, 2034 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2693 | 2690 | -12% | -1% | 2668 | -20% | -5% | 2555 | -22% | -9% | 14% of 2690 | +34197% |
| soltracker | 3852 | 3846 | -17% | -49% | 3751 | -30% | -59% | 3429 | -40% | -63% | 15% of 3849 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7606 | 7593 | -14% | -18% | 7478 | -26% | -46% | 7048 | -32% | -53% | 18% of 7600 | +12260% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2034 | 2031 | -6% | -3% | 1993 | -32% | -33% | 1898 | -32% | -49% | 21% of 2032 | +45780% |
| pass | 5572 | 5562 | -17% | -25% | 5485 | -23% | -48% | 5150 | -32% | -54% | 16% of 5568 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4828 | 4820 | -17% | -47% | 4720 | -31% | -59% | 4372 | -39% | -63% | 17% of 4824 | +99% |
| yes | 2778 | 2773 | -8% | -0% | 2758 | -17% | -3% | 2676 | -21% | -7% | 19% of 2776 | +33080% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4899 | 4889 | -15% | -40% | 4796 | -29% | -56% | 4479 | -38% | -61% | 20% of 4896 | +97% |
| yes | 2693 | 2690 | -12% | -1% | 2668 | -20% | -5% | 2555 | -22% | -9% | 14% of 2690 | +34197% |
