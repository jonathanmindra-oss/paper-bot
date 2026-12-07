# Coin tracker

Updated 2026-12-07 07:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6491 (each once, at first sight)
- Scam filter: 4712 pass, 1779 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1180 | 1168 | -9% | -7% | 1130 | -34% | -36% | 1015 | -40% | -49% | 36% of 1172 | +68% |
| jup_trend | 2399 | 2399 | -11% | -1% | 2367 | -16% | -3% | 2255 | -20% | -6% | 12% of 2399 | +38537% |
| soltracker | 3076 | 3054 | -15% | -49% | 2956 | -27% | -60% | 2696 | -39% | -64% | 15% of 3057 | +116% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6491 | 6457 | -13% | -13% | 6290 | -23% | -41% | 5819 | -31% | -51% | 17% of 6464 | +14561% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1779 | 1775 | -5% | -2% | 1742 | -30% | -24% | 1610 | -31% | -38% | 20% of 1776 | +52360% |
| pass | 4712 | 4682 | -15% | -20% | 4548 | -21% | -45% | 4209 | -31% | -53% | 17% of 4688 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3929 | 3901 | -16% | -47% | 3779 | -29% | -59% | 3418 | -40% | -64% | 17% of 3905 | +106% |
| yes | 2562 | 2556 | -7% | -0% | 2511 | -15% | -3% | 2401 | -19% | -6% | 18% of 2559 | +36327% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4078 | 4044 | -14% | -40% | 3909 | -28% | -56% | 3550 | -38% | -61% | 21% of 4051 | +103% |
| yes | 2399 | 2399 | -11% | -1% | 2367 | -16% | -3% | 2255 | -20% | -6% | 12% of 2399 | +38537% |
