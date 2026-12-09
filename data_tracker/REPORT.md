# Coin tracker

Updated 2026-12-09 12:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7686 (each once, at first sight)
- Scam filter: 5629 pass, 2057 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2708 | 2702 | -12% | -1% | 2687 | -20% | -5% | 2567 | -22% | -9% | 14% of 2702 | +33955% |
| soltracker | 3918 | 3898 | -17% | -49% | 3834 | -29% | -59% | 3472 | -40% | -64% | 15% of 3901 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7686 | 7656 | -14% | -18% | 7578 | -25% | -46% | 7103 | -32% | -54% | 18% of 7663 | +12100% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2057 | 2052 | -6% | -3% | 2027 | -32% | -35% | 1905 | -33% | -50% | 21% of 2053 | +45016% |
| pass | 5629 | 5604 | -17% | -25% | 5551 | -23% | -48% | 5198 | -32% | -54% | 16% of 5610 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4897 | 4875 | -18% | -47% | 4807 | -30% | -59% | 4419 | -40% | -64% | 17% of 4879 | +100% |
| yes | 2789 | 2781 | -8% | -0% | 2771 | -17% | -3% | 2684 | -21% | -7% | 19% of 2784 | +32925% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4964 | 4940 | -15% | -40% | 4877 | -28% | -56% | 4522 | -38% | -61% | 20% of 4947 | +98% |
| yes | 2708 | 2702 | -12% | -1% | 2687 | -20% | -5% | 2567 | -22% | -9% | 14% of 2702 | +33955% |
