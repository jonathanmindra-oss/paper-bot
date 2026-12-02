# Coin tracker

Updated 2026-12-02 05:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2557 (each once, at first sight)
- Scam filter: 1776 pass, 781 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 311 | 301 | -22% | -30% | 273 | -41% | -54% | 149 | -51% | -68% | 30% of 303 | +60% |
| jup_trend | 1397 | 1392 | -7% | -0% | 1307 | -9% | -2% | 1021 | -9% | -0% | 6% of 1392 | +69746% |
| soltracker | 922 | 915 | -14% | -46% | 828 | -35% | -59% | 561 | -41% | -62% | 12% of 915 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2557 | 2536 | -10% | -3% | 2343 | -20% | -10% | 1694 | -22% | -12% | 11% of 2538 | +38937% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 781 | 775 | -3% | -0% | 725 | -16% | -2% | 562 | -17% | -2% | 13% of 775 | +125736% |
| pass | 1776 | 1761 | -14% | -6% | 1618 | -23% | -19% | 1132 | -25% | -24% | 9% of 1763 | +43% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1151 | 1140 | -18% | -49% | 1036 | -38% | -60% | 674 | -45% | -64% | 14% of 1141 | +69% |
| yes | 1406 | 1396 | -5% | -0% | 1307 | -7% | -1% | 1020 | -7% | -0% | 8% of 1397 | +69745% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1160 | 1144 | -15% | -44% | 1036 | -35% | -58% | 673 | -43% | -62% | 16% of 1146 | +68% |
| yes | 1397 | 1392 | -7% | -0% | 1307 | -9% | -2% | 1021 | -9% | -0% | 6% of 1392 | +69746% |
