# Coin tracker

Updated 2026-12-04 02:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4231 (each once, at first sight)
- Scam filter: 3015 pass, 1216 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 656 | 645 | -5% | -16% | 607 | -38% | -51% | 454 | -50% | -70% | 34% of 649 | +82% |
| jup_trend | 1877 | 1863 | -9% | -0% | 1816 | -12% | -2% | 1600 | -16% | -4% | 9% of 1863 | +50212% |
| soltracker | 1816 | 1796 | -11% | -51% | 1666 | -21% | -60% | 1333 | -36% | -63% | 12% of 1797 | +129% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4231 | 4186 | -10% | -7% | 3974 | -18% | -30% | 3285 | -27% | -42% | 14% of 4191 | +23008% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1216 | 1209 | -3% | -1% | 1163 | -25% | -9% | 978 | -25% | -15% | 16% of 1209 | +78427% |
| pass | 3015 | 2977 | -13% | -12% | 2811 | -16% | -36% | 2307 | -28% | -48% | 13% of 2982 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2280 | 2255 | -12% | -50% | 2098 | -25% | -60% | 1670 | -39% | -65% | 15% of 2257 | +118% |
| yes | 1951 | 1931 | -6% | -0% | 1876 | -11% | -2% | 1615 | -15% | -3% | 13% of 1934 | +48607% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2340 | 2309 | -10% | -45% | 2144 | -23% | -58% | 1685 | -38% | -63% | 18% of 2314 | +117% |
| yes | 1877 | 1863 | -9% | -0% | 1816 | -12% | -2% | 1600 | -16% | -4% | 9% of 1863 | +50212% |
