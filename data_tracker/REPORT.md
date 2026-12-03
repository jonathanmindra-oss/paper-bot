# Coin tracker

Updated 2026-12-03 21:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4044 (each once, at first sight)
- Scam filter: 2871 pass, 1173 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 624 | 610 | -5% | -20% | 578 | -39% | -54% | 409 | -50% | -70% | 34% of 614 | +85% |
| jup_trend | 1826 | 1820 | -9% | -0% | 1757 | -11% | -2% | 1549 | -15% | -3% | 9% of 1820 | +51896% |
| soltracker | 1709 | 1681 | -11% | -51% | 1560 | -19% | -60% | 1236 | -34% | -63% | 12% of 1682 | +128% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4044 | 3996 | -9% | -7% | 3781 | -17% | -27% | 3100 | -26% | -39% | 13% of 4001 | +24178% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1173 | 1169 | -2% | -1% | 1124 | -25% | -8% | 930 | -24% | -13% | 16% of 1169 | +81148% |
| pass | 2871 | 2827 | -12% | -11% | 2657 | -14% | -34% | 2170 | -26% | -46% | 13% of 2832 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2152 | 2117 | -12% | -50% | 1972 | -24% | -60% | 1539 | -38% | -65% | 15% of 2119 | +118% |
| yes | 1892 | 1879 | -6% | -0% | 1809 | -10% | -2% | 1561 | -13% | -3% | 12% of 1882 | +50405% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2204 | 2162 | -10% | -46% | 2024 | -22% | -58% | 1551 | -36% | -63% | 17% of 2167 | +117% |
| yes | 1826 | 1820 | -9% | -0% | 1757 | -11% | -2% | 1549 | -15% | -3% | 9% of 1820 | +51896% |
