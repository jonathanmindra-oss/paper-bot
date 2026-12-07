# Coin tracker

Updated 2026-12-07 05:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6464 (each once, at first sight)
- Scam filter: 4688 pass, 1776 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1172 | 1155 | -9% | -9% | 1128 | -34% | -36% | 1010 | -40% | -49% | 36% of 1159 | +68% |
| jup_trend | 2399 | 2395 | -11% | -1% | 2353 | -15% | -3% | 2250 | -20% | -6% | 12% of 2395 | +38766% |
| soltracker | 3057 | 3037 | -15% | -49% | 2940 | -27% | -59% | 2682 | -39% | -64% | 15% of 3040 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6464 | 6424 | -12% | -13% | 6258 | -23% | -41% | 5796 | -31% | -51% | 17% of 6431 | +14636% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1776 | 1770 | -5% | -2% | 1736 | -30% | -24% | 1603 | -31% | -38% | 20% of 1771 | +52541% |
| pass | 4688 | 4654 | -15% | -20% | 4522 | -20% | -45% | 4193 | -31% | -53% | 16% of 4660 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3905 | 3877 | -16% | -47% | 3759 | -29% | -59% | 3404 | -40% | -64% | 17% of 3881 | +107% |
| yes | 2559 | 2547 | -7% | -0% | 2499 | -15% | -3% | 2392 | -18% | -6% | 17% of 2550 | +36502% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4051 | 4015 | -14% | -40% | 3891 | -28% | -56% | 3532 | -38% | -61% | 20% of 4022 | +103% |
| yes | 2399 | 2395 | -11% | -1% | 2353 | -15% | -3% | 2250 | -20% | -6% | 12% of 2395 | +38766% |
