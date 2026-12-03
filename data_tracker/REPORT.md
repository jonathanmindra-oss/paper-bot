# Coin tracker

Updated 2026-12-03 22:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4085 (each once, at first sight)
- Scam filter: 2899 pass, 1186 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 630 | 621 | -5% | -19% | 586 | -38% | -54% | 422 | -50% | -70% | 34% of 625 | +85% |
| jup_trend | 1838 | 1826 | -9% | -0% | 1765 | -12% | -2% | 1565 | -15% | -3% | 9% of 1826 | +51661% |
| soltracker | 1733 | 1708 | -11% | -51% | 1588 | -19% | -60% | 1258 | -35% | -63% | 12% of 1709 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4085 | 4040 | -10% | -7% | 3825 | -17% | -28% | 3147 | -26% | -40% | 14% of 4045 | +23901% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1186 | 1174 | -2% | -1% | 1129 | -25% | -9% | 941 | -25% | -14% | 16% of 1174 | +80788% |
| pass | 2899 | 2866 | -13% | -11% | 2696 | -15% | -35% | 2206 | -27% | -46% | 13% of 2871 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2181 | 2150 | -12% | -50% | 2003 | -24% | -60% | 1568 | -38% | -65% | 15% of 2152 | +119% |
| yes | 1904 | 1890 | -6% | -0% | 1822 | -10% | -2% | 1579 | -14% | -3% | 12% of 1893 | +50046% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2233 | 2200 | -10% | -45% | 2060 | -22% | -58% | 1582 | -37% | -63% | 18% of 2205 | +117% |
| yes | 1838 | 1826 | -9% | -0% | 1765 | -12% | -2% | 1565 | -15% | -3% | 9% of 1826 | +51661% |
