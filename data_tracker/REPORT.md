# Coin tracker

Updated 2026-12-04 03:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4266 (each once, at first sight)
- Scam filter: 3044 pass, 1222 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 660 | 654 | -5% | -15% | 621 | -37% | -50% | 467 | -51% | -71% | 34% of 658 | +80% |
| jup_trend | 1889 | 1881 | -9% | -0% | 1826 | -12% | -2% | 1615 | -16% | -4% | 9% of 1881 | +49937% |
| soltracker | 1836 | 1815 | -10% | -51% | 1709 | -21% | -59% | 1356 | -36% | -63% | 12% of 1816 | +127% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4266 | 4232 | -9% | -7% | 4041 | -18% | -30% | 3333 | -27% | -43% | 14% of 4237 | +22627% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1222 | 1219 | -3% | -1% | 1174 | -25% | -9% | 988 | -26% | -15% | 16% of 1219 | +77693% |
| pass | 3044 | 3013 | -12% | -11% | 2867 | -16% | -36% | 2345 | -28% | -48% | 13% of 3018 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2305 | 2279 | -12% | -50% | 2151 | -25% | -60% | 1702 | -40% | -65% | 15% of 2281 | +116% |
| yes | 1961 | 1953 | -7% | -0% | 1890 | -11% | -2% | 1631 | -15% | -3% | 13% of 1956 | +48247% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2363 | 2337 | -10% | -45% | 2201 | -23% | -57% | 1718 | -38% | -63% | 18% of 2342 | +115% |
| yes | 1889 | 1881 | -9% | -0% | 1826 | -12% | -2% | 1615 | -16% | -4% | 9% of 1881 | +49937% |
