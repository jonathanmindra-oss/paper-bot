# Coin tracker

Updated 2026-12-02 15:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2859 (each once, at first sight)
- Scam filter: 1985 pass, 874 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 365 | 350 | -16% | -27% | 319 | -42% | -55% | 215 | -51% | -68% | 31% of 353 | +62% |
| jup_trend | 1476 | 1464 | -7% | -0% | 1428 | -10% | -2% | 1164 | -10% | -1% | 7% of 1464 | +63839% |
| soltracker | 1105 | 1079 | -14% | -47% | 982 | -6% | -58% | 695 | -39% | -62% | 12% of 1079 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2859 | 2808 | -10% | -3% | 2654 | -11% | -12% | 2021 | -23% | -17% | 11% of 2811 | +34404% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 874 | 854 | -4% | -0% | 805 | -16% | -3% | 651 | -18% | -4% | 14% of 854 | +113263% |
| pass | 1985 | 1954 | -12% | -6% | 1849 | -8% | -20% | 1370 | -25% | -28% | 10% of 1957 | +72% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1372 | 1337 | -15% | -48% | 1218 | -14% | -60% | 853 | -43% | -64% | 14% of 1338 | +120% |
| yes | 1487 | 1471 | -5% | -0% | 1436 | -8% | -1% | 1168 | -8% | -1% | 9% of 1473 | +63484% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1383 | 1344 | -13% | -43% | 1226 | -12% | -57% | 857 | -40% | -62% | 16% of 1347 | +120% |
| yes | 1476 | 1464 | -7% | -0% | 1428 | -10% | -2% | 1164 | -10% | -1% | 7% of 1464 | +63839% |
