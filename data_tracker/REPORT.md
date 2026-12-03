# Coin tracker

Updated 2026-12-03 22:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4081 (each once, at first sight)
- Scam filter: 2897 pass, 1184 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 628 | 620 | -5% | -19% | 585 | -38% | -54% | 420 | -50% | -70% | 34% of 624 | +85% |
| jup_trend | 1836 | 1826 | -9% | -0% | 1762 | -12% | -2% | 1565 | -15% | -3% | 9% of 1826 | +51749% |
| soltracker | 1733 | 1708 | -11% | -51% | 1572 | -19% | -60% | 1258 | -35% | -63% | 12% of 1709 | +128% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4081 | 4039 | -10% | -7% | 3805 | -17% | -27% | 3145 | -26% | -40% | 14% of 4044 | +24026% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1184 | 1173 | -2% | -1% | 1124 | -25% | -8% | 941 | -25% | -14% | 16% of 1173 | +81148% |
| pass | 2897 | 2866 | -13% | -11% | 2681 | -14% | -35% | 2204 | -27% | -46% | 13% of 2871 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2180 | 2150 | -12% | -50% | 1987 | -24% | -60% | 1566 | -38% | -65% | 15% of 2152 | +118% |
| yes | 1901 | 1889 | -6% | -0% | 1818 | -10% | -2% | 1579 | -14% | -3% | 12% of 1892 | +50156% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2231 | 2199 | -10% | -45% | 2043 | -22% | -58% | 1580 | -37% | -63% | 18% of 2204 | +116% |
| yes | 1836 | 1826 | -9% | -0% | 1762 | -12% | -2% | 1565 | -15% | -3% | 9% of 1826 | +51749% |
