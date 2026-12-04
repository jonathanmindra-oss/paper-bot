# Coin tracker

Updated 2026-12-04 03:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4264 (each once, at first sight)
- Scam filter: 3042 pass, 1222 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 660 | 654 | -5% | -15% | 620 | -37% | -50% | 462 | -51% | -70% | 34% of 658 | +80% |
| jup_trend | 1887 | 1881 | -9% | -0% | 1826 | -12% | -2% | 1614 | -16% | -4% | 9% of 1881 | +49937% |
| soltracker | 1836 | 1815 | -10% | -51% | 1709 | -21% | -59% | 1356 | -36% | -63% | 12% of 1816 | +127% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4264 | 4232 | -9% | -7% | 4040 | -18% | -30% | 3327 | -27% | -43% | 14% of 4237 | +22633% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1222 | 1219 | -3% | -1% | 1173 | -25% | -9% | 985 | -26% | -15% | 16% of 1219 | +77759% |
| pass | 3042 | 3013 | -12% | -11% | 2867 | -16% | -36% | 2342 | -28% | -48% | 13% of 3018 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2304 | 2279 | -12% | -50% | 2151 | -25% | -60% | 1699 | -40% | -65% | 15% of 2281 | +116% |
| yes | 1960 | 1953 | -7% | -0% | 1889 | -11% | -2% | 1628 | -15% | -3% | 13% of 1956 | +48273% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2363 | 2337 | -10% | -45% | 2200 | -23% | -57% | 1713 | -38% | -63% | 18% of 2342 | +115% |
| yes | 1887 | 1881 | -9% | -0% | 1826 | -12% | -2% | 1614 | -16% | -4% | 9% of 1881 | +49937% |
