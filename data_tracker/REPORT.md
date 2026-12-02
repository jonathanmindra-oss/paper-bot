# Coin tracker

Updated 2026-12-02 16:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2866 (each once, at first sight)
- Scam filter: 1990 pass, 876 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 366 | 352 | -16% | -27% | 319 | -42% | -55% | 220 | -51% | -68% | 31% of 355 | +62% |
| jup_trend | 1482 | 1464 | -7% | -0% | 1429 | -10% | -2% | 1172 | -10% | -1% | 7% of 1464 | +63795% |
| soltracker | 1105 | 1079 | -14% | -47% | 982 | -6% | -58% | 704 | -39% | -62% | 12% of 1079 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2866 | 2810 | -10% | -3% | 2655 | -11% | -12% | 2039 | -23% | -17% | 11% of 2813 | +34392% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 876 | 856 | -4% | -0% | 805 | -16% | -3% | 655 | -18% | -4% | 14% of 856 | +113263% |
| pass | 1990 | 1954 | -12% | -6% | 1850 | -8% | -20% | 1384 | -25% | -28% | 10% of 1957 | +72% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1372 | 1338 | -15% | -48% | 1219 | -14% | -60% | 865 | -42% | -64% | 14% of 1339 | +120% |
| yes | 1494 | 1472 | -5% | -0% | 1436 | -8% | -1% | 1174 | -8% | -1% | 9% of 1474 | +63484% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1384 | 1346 | -13% | -43% | 1226 | -12% | -57% | 867 | -40% | -62% | 16% of 1349 | +120% |
| yes | 1482 | 1464 | -7% | -0% | 1429 | -10% | -2% | 1172 | -10% | -1% | 7% of 1464 | +63795% |
