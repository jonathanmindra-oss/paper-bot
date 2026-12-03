# Coin tracker

Updated 2026-12-03 23:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4114 (each once, at first sight)
- Scam filter: 2923 pass, 1191 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 633 | 624 | -5% | -18% | 588 | -38% | -53% | 428 | -50% | -70% | 34% of 628 | +84% |
| jup_trend | 1846 | 1834 | -9% | -0% | 1771 | -12% | -2% | 1575 | -15% | -4% | 9% of 1834 | +51486% |
| soltracker | 1752 | 1723 | -11% | -51% | 1601 | -20% | -60% | 1270 | -35% | -63% | 12% of 1724 | +129% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4114 | 4065 | -9% | -7% | 3846 | -18% | -28% | 3175 | -26% | -40% | 14% of 4070 | +23771% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1191 | 1180 | -2% | -1% | 1129 | -25% | -9% | 949 | -25% | -14% | 16% of 1180 | +80788% |
| pass | 2923 | 2885 | -12% | -11% | 2717 | -15% | -35% | 2226 | -27% | -46% | 13% of 2890 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2203 | 2169 | -12% | -50% | 2018 | -24% | -60% | 1585 | -38% | -65% | 15% of 2171 | +118% |
| yes | 1911 | 1896 | -6% | -0% | 1828 | -10% | -2% | 1590 | -14% | -3% | 12% of 1899 | +49882% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2254 | 2217 | -10% | -46% | 2061 | -22% | -58% | 1600 | -37% | -63% | 18% of 2222 | +117% |
| yes | 1846 | 1834 | -9% | -0% | 1771 | -12% | -2% | 1575 | -15% | -4% | 9% of 1834 | +51486% |
