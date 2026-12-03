# Coin tracker

Updated 2026-12-03 17:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3833 (each once, at first sight)
- Scam filter: 2704 pass, 1129 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 590 | 581 | -5% | -24% | 526 | -40% | -56% | 373 | -49% | -70% | 32% of 585 | +90% |
| jup_trend | 1769 | 1758 | -8% | -0% | 1727 | -11% | -2% | 1490 | -14% | -3% | 9% of 1758 | +52796% |
| soltracker | 1588 | 1560 | -11% | -51% | 1466 | -17% | -59% | 1133 | -33% | -62% | 12% of 1560 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3833 | 3785 | -9% | -6% | 3608 | -16% | -24% | 2907 | -24% | -35% | 13% of 3789 | +25335% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1129 | 1124 | -1% | -1% | 1072 | -23% | -7% | 884 | -22% | -11% | 16% of 1124 | +85081% |
| pass | 2704 | 2661 | -13% | -10% | 2536 | -13% | -34% | 2023 | -25% | -43% | 12% of 2665 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2006 | 1974 | -12% | -50% | 1847 | -22% | -60% | 1407 | -37% | -64% | 15% of 1975 | +123% |
| yes | 1827 | 1811 | -6% | -0% | 1761 | -10% | -2% | 1500 | -12% | -2% | 11% of 1814 | +51778% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2064 | 2027 | -10% | -46% | 1881 | -21% | -58% | 1417 | -36% | -63% | 17% of 2031 | +122% |
| yes | 1769 | 1758 | -8% | -0% | 1727 | -11% | -2% | 1490 | -14% | -3% | 9% of 1758 | +52796% |
