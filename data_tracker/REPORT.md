# Coin tracker

Updated 2026-12-02 21:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3077 (each once, at first sight)
- Scam filter: 2152 pass, 925 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 406 | 391 | -4% | -29% | 357 | -44% | -58% | 263 | -44% | -66% | 33% of 395 | +71% |
| jup_trend | 1540 | 1525 | -8% | -0% | 1467 | -11% | -2% | 1253 | -12% | -1% | 8% of 1525 | +62143% |
| soltracker | 1224 | 1205 | -9% | -48% | 1095 | -11% | -59% | 796 | -37% | -62% | 12% of 1205 | +129% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3077 | 3029 | -9% | -4% | 2832 | -13% | -15% | 2249 | -23% | -20% | 12% of 3033 | +32248% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 925 | 913 | +1% | -1% | 866 | -19% | -3% | 706 | -16% | -5% | 15% of 913 | +105290% |
| pass | 2152 | 2116 | -13% | -8% | 1966 | -11% | -24% | 1543 | -26% | -33% | 11% of 2120 | +73% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1523 | 1496 | -12% | -49% | 1357 | -18% | -60% | 993 | -40% | -64% | 14% of 1497 | +119% |
| yes | 1554 | 1533 | -6% | -0% | 1475 | -9% | -1% | 1256 | -10% | -1% | 10% of 1536 | +61806% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1537 | 1504 | -10% | -45% | 1365 | -16% | -58% | 996 | -37% | -61% | 16% of 1508 | +119% |
| yes | 1540 | 1525 | -8% | -0% | 1467 | -11% | -2% | 1253 | -12% | -1% | 8% of 1525 | +62143% |
