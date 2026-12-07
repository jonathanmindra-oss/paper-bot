# Coin tracker

Updated 2026-12-07 05:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6438 (each once, at first sight)
- Scam filter: 4667 pass, 1771 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1165 | 1147 | -9% | -9% | 1126 | -34% | -36% | 1006 | -40% | -49% | 36% of 1151 | +68% |
| jup_trend | 2396 | 2388 | -11% | -1% | 2351 | -15% | -3% | 2249 | -20% | -6% | 12% of 2388 | +38799% |
| soltracker | 3040 | 3026 | -15% | -49% | 2929 | -27% | -59% | 2671 | -39% | -64% | 15% of 3029 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6438 | 6398 | -13% | -13% | 6243 | -23% | -41% | 5780 | -31% | -51% | 17% of 6405 | +14671% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1771 | 1766 | -5% | -2% | 1733 | -30% | -24% | 1598 | -31% | -38% | 20% of 1767 | +52631% |
| pass | 4667 | 4632 | -16% | -20% | 4510 | -20% | -45% | 4182 | -31% | -53% | 16% of 4638 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3884 | 3861 | -16% | -47% | 3746 | -28% | -59% | 3388 | -40% | -64% | 17% of 3865 | +107% |
| yes | 2554 | 2537 | -7% | -0% | 2497 | -15% | -3% | 2392 | -18% | -6% | 17% of 2540 | +36531% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4028 | 3996 | -14% | -40% | 3878 | -28% | -56% | 3517 | -38% | -61% | 20% of 4003 | +104% |
| yes | 2396 | 2388 | -11% | -1% | 2351 | -15% | -3% | 2249 | -20% | -6% | 12% of 2388 | +38799% |
