# Coin tracker

Updated 2026-12-03 23:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4119 (each once, at first sight)
- Scam filter: 2928 pass, 1191 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 636 | 624 | -5% | -18% | 590 | -38% | -53% | 429 | -50% | -70% | 34% of 628 | +84% |
| jup_trend | 1848 | 1836 | -9% | -0% | 1774 | -12% | -2% | 1578 | -15% | -4% | 9% of 1836 | +51399% |
| soltracker | 1752 | 1732 | -11% | -51% | 1601 | -20% | -60% | 1270 | -35% | -63% | 12% of 1733 | +129% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4119 | 4076 | -10% | -7% | 3851 | -18% | -28% | 3178 | -26% | -40% | 14% of 4081 | +23740% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1191 | 1184 | -3% | -1% | 1129 | -25% | -9% | 950 | -25% | -14% | 15% of 1184 | +80788% |
| pass | 2928 | 2892 | -12% | -11% | 2722 | -15% | -35% | 2228 | -27% | -46% | 13% of 2897 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2205 | 2178 | -12% | -50% | 2021 | -24% | -60% | 1585 | -38% | -65% | 15% of 2180 | +118% |
| yes | 1914 | 1898 | -6% | -0% | 1830 | -11% | -2% | 1593 | -14% | -3% | 12% of 1901 | +49828% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2257 | 2226 | -10% | -46% | 2063 | -22% | -58% | 1600 | -37% | -63% | 18% of 2231 | +117% |
| yes | 1848 | 1836 | -9% | -0% | 1774 | -12% | -2% | 1578 | -15% | -4% | 9% of 1836 | +51399% |
