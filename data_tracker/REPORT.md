# Coin tracker

Updated 2026-12-03 22:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4081 (each once, at first sight)
- Scam filter: 2897 pass, 1184 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 628 | 619 | -5% | -19% | 585 | -38% | -54% | 420 | -50% | -70% | 34% of 623 | +85% |
| jup_trend | 1836 | 1824 | -9% | -0% | 1760 | -11% | -2% | 1565 | -15% | -3% | 9% of 1824 | +51807% |
| soltracker | 1733 | 1708 | -11% | -51% | 1572 | -19% | -60% | 1245 | -34% | -63% | 12% of 1709 | +128% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4081 | 4036 | -10% | -7% | 3803 | -17% | -27% | 3132 | -26% | -40% | 14% of 4041 | +24038% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1184 | 1172 | -2% | -1% | 1124 | -25% | -8% | 939 | -24% | -14% | 16% of 1172 | +81148% |
| pass | 2897 | 2864 | -13% | -11% | 2679 | -14% | -34% | 2193 | -27% | -46% | 13% of 2869 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2180 | 2149 | -12% | -50% | 1987 | -24% | -60% | 1553 | -38% | -65% | 15% of 2151 | +118% |
| yes | 1901 | 1887 | -6% | -0% | 1816 | -10% | -2% | 1579 | -14% | -3% | 12% of 1890 | +50211% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2231 | 2198 | -10% | -45% | 2043 | -22% | -58% | 1567 | -37% | -63% | 18% of 2203 | +116% |
| yes | 1836 | 1824 | -9% | -0% | 1760 | -11% | -2% | 1565 | -15% | -3% | 9% of 1824 | +51807% |
