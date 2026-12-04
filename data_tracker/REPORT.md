# Coin tracker

Updated 2026-12-04 05:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4303 (each once, at first sight)
- Scam filter: 3072 pass, 1231 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 669 | 656 | -5% | -14% | 626 | -36% | -49% | 476 | -51% | -70% | 35% of 660 | +80% |
| jup_trend | 1900 | 1890 | -9% | -0% | 1838 | -13% | -2% | 1617 | -16% | -4% | 9% of 1890 | +49611% |
| soltracker | 1854 | 1835 | -11% | -51% | 1733 | -21% | -59% | 1376 | -36% | -63% | 12% of 1836 | +127% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4303 | 4262 | -9% | -7% | 4081 | -18% | -30% | 3364 | -28% | -44% | 14% of 4267 | +22406% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1231 | 1223 | -3% | -1% | 1186 | -25% | -9% | 997 | -26% | -16% | 16% of 1223 | +76907% |
| pass | 3072 | 3039 | -12% | -11% | 2895 | -16% | -37% | 2367 | -28% | -49% | 13% of 3044 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2328 | 2303 | -12% | -50% | 2180 | -25% | -60% | 1728 | -40% | -65% | 15% of 2305 | +116% |
| yes | 1975 | 1959 | -7% | -0% | 1901 | -11% | -2% | 1636 | -15% | -3% | 13% of 1962 | +47968% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2389 | 2358 | -10% | -45% | 2229 | -23% | -57% | 1747 | -38% | -63% | 18% of 2363 | +114% |
| yes | 1900 | 1890 | -9% | -0% | 1838 | -13% | -2% | 1617 | -16% | -4% | 9% of 1890 | +49611% |
