# Coin tracker

Updated 2026-12-02 18:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2945 (each once, at first sight)
- Scam filter: 2052 pass, 893 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 387 | 371 | -3% | -30% | 331 | -42% | -56% | 231 | -49% | -67% | 33% of 375 | +60% |
| jup_trend | 1496 | 1489 | -7% | -0% | 1443 | -10% | -2% | 1202 | -11% | -1% | 8% of 1489 | +63176% |
| soltracker | 1151 | 1133 | -9% | -47% | 1021 | -8% | -58% | 740 | -38% | -62% | 12% of 1133 | +131% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2945 | 2904 | -8% | -3% | 2716 | -12% | -13% | 2114 | -23% | -18% | 12% of 2908 | +33620% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 893 | 884 | +2% | -1% | 830 | -17% | -3% | 676 | -17% | -4% | 14% of 884 | +109854% |
| pass | 2052 | 2020 | -13% | -7% | 1886 | -9% | -21% | 1438 | -26% | -30% | 11% of 2024 | +71% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1433 | 1405 | -11% | -48% | 1264 | -16% | -60% | 912 | -41% | -64% | 14% of 1406 | +118% |
| yes | 1512 | 1499 | -5% | -0% | 1452 | -8% | -1% | 1202 | -9% | -1% | 10% of 1502 | +62785% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1449 | 1415 | -9% | -44% | 1273 | -13% | -57% | 912 | -39% | -62% | 16% of 1419 | +118% |
| yes | 1496 | 1489 | -7% | -0% | 1443 | -10% | -2% | 1202 | -11% | -1% | 8% of 1489 | +63176% |
