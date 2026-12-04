# Coin tracker

Updated 2026-12-04 02:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4234 (each once, at first sight)
- Scam filter: 3017 pass, 1217 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 658 | 647 | -5% | -15% | 609 | -38% | -51% | 457 | -51% | -70% | 34% of 651 | +82% |
| jup_trend | 1878 | 1868 | -9% | -0% | 1817 | -12% | -2% | 1603 | -16% | -4% | 9% of 1868 | +50184% |
| soltracker | 1816 | 1796 | -11% | -51% | 1682 | -21% | -60% | 1333 | -36% | -63% | 12% of 1797 | +128% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4234 | 4193 | -10% | -7% | 3993 | -18% | -30% | 3289 | -27% | -42% | 14% of 4198 | +22899% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1217 | 1211 | -3% | -1% | 1169 | -25% | -9% | 978 | -25% | -15% | 16% of 1211 | +78025% |
| pass | 3017 | 2982 | -13% | -12% | 2824 | -16% | -36% | 2311 | -28% | -48% | 13% of 2987 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2281 | 2255 | -12% | -50% | 2116 | -25% | -60% | 1672 | -39% | -65% | 15% of 2257 | +118% |
| yes | 1953 | 1938 | -6% | -0% | 1877 | -11% | -2% | 1617 | -15% | -3% | 13% of 1941 | +48581% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2342 | 2311 | -10% | -45% | 2162 | -23% | -58% | 1686 | -38% | -63% | 18% of 2316 | +116% |
| yes | 1878 | 1868 | -9% | -0% | 1817 | -12% | -2% | 1603 | -16% | -4% | 9% of 1868 | +50184% |
