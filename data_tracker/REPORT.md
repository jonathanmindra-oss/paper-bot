# Coin tracker

Updated 2026-12-03 18:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3909 (each once, at first sight)
- Scam filter: 2761 pass, 1148 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 602 | 590 | -5% | -22% | 541 | -39% | -56% | 385 | -50% | -70% | 33% of 594 | +90% |
| jup_trend | 1793 | 1776 | -9% | -0% | 1740 | -11% | -2% | 1501 | -14% | -3% | 9% of 1776 | +52402% |
| soltracker | 1628 | 1601 | -10% | -51% | 1492 | -18% | -59% | 1166 | -32% | -63% | 12% of 1601 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3909 | 3853 | -9% | -6% | 3660 | -16% | -25% | 2962 | -24% | -36% | 13% of 3857 | +24976% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1148 | 1130 | -1% | -1% | 1085 | -23% | -7% | 897 | -23% | -11% | 15% of 1130 | +84062% |
| pass | 2761 | 2723 | -12% | -11% | 2575 | -13% | -34% | 2065 | -25% | -44% | 12% of 2727 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2053 | 2021 | -12% | -50% | 1883 | -23% | -60% | 1446 | -36% | -64% | 15% of 2022 | +122% |
| yes | 1856 | 1832 | -6% | -0% | 1777 | -10% | -2% | 1516 | -12% | -2% | 12% of 1835 | +51312% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2102 | 2063 | -10% | -46% | 1920 | -21% | -58% | 1461 | -35% | -63% | 17% of 2067 | +121% |
| yes | 1793 | 1776 | -9% | -0% | 1740 | -11% | -2% | 1501 | -14% | -3% | 9% of 1776 | +52402% |
