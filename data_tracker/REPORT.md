# Coin tracker

Updated 2026-12-03 22:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4065 (each once, at first sight)
- Scam filter: 2885 pass, 1180 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 628 | 614 | -5% | -19% | 581 | -39% | -54% | 412 | -50% | -69% | 34% of 618 | +85% |
| jup_trend | 1829 | 1822 | -9% | -0% | 1758 | -11% | -2% | 1557 | -15% | -3% | 9% of 1822 | +51866% |
| soltracker | 1724 | 1690 | -11% | -51% | 1560 | -19% | -60% | 1236 | -34% | -63% | 12% of 1691 | +128% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4065 | 4011 | -9% | -7% | 3785 | -17% | -27% | 3110 | -26% | -39% | 13% of 4016 | +24152% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1180 | 1170 | -2% | -1% | 1124 | -25% | -8% | 933 | -24% | -13% | 16% of 1170 | +81148% |
| pass | 2885 | 2841 | -13% | -11% | 2661 | -14% | -34% | 2177 | -26% | -46% | 13% of 2846 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2168 | 2127 | -12% | -50% | 1974 | -24% | -60% | 1540 | -38% | -65% | 15% of 2129 | +118% |
| yes | 1897 | 1884 | -6% | -0% | 1811 | -10% | -2% | 1570 | -14% | -3% | 12% of 1887 | +50349% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2222 | 2175 | -10% | -46% | 2027 | -22% | -58% | 1553 | -36% | -63% | 17% of 2180 | +116% |
| yes | 1829 | 1822 | -9% | -0% | 1758 | -11% | -2% | 1557 | -15% | -3% | 9% of 1822 | +51866% |
