# Coin tracker

Updated 2026-12-03 22:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4071 (each once, at first sight)
- Scam filter: 2891 pass, 1180 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 628 | 618 | -5% | -19% | 585 | -38% | -54% | 418 | -50% | -70% | 34% of 622 | +85% |
| jup_trend | 1835 | 1824 | -9% | -0% | 1759 | -11% | -2% | 1563 | -15% | -3% | 9% of 1824 | +51837% |
| soltracker | 1724 | 1690 | -11% | -51% | 1572 | -19% | -60% | 1245 | -34% | -63% | 12% of 1691 | +128% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4071 | 4017 | -9% | -7% | 3802 | -17% | -27% | 3129 | -26% | -40% | 14% of 4022 | +24045% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1180 | 1170 | -2% | -1% | 1124 | -25% | -8% | 939 | -24% | -14% | 16% of 1170 | +81148% |
| pass | 2891 | 2847 | -12% | -11% | 2678 | -14% | -34% | 2190 | -26% | -46% | 13% of 2852 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2171 | 2131 | -12% | -50% | 1987 | -24% | -60% | 1552 | -38% | -65% | 15% of 2133 | +118% |
| yes | 1900 | 1886 | -6% | -0% | 1815 | -10% | -2% | 1577 | -14% | -3% | 12% of 1889 | +50239% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2222 | 2179 | -10% | -46% | 2043 | -22% | -58% | 1566 | -37% | -63% | 18% of 2184 | +116% |
| yes | 1835 | 1824 | -9% | -0% | 1759 | -11% | -2% | 1563 | -15% | -3% | 9% of 1824 | +51837% |
