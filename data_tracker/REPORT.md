# Coin tracker

Updated 2026-12-04 11:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4480 (each once, at first sight)
- Scam filter: 3212 pass, 1268 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 718 | 703 | -4% | -10% | 665 | -35% | -44% | 525 | -50% | -69% | 34% of 707 | +76% |
| jup_trend | 1924 | 1920 | -10% | -1% | 1900 | -13% | -3% | 1726 | -16% | -4% | 9% of 1920 | +47994% |
| soltracker | 1958 | 1934 | -11% | -51% | 1854 | -19% | -60% | 1466 | -37% | -63% | 13% of 1935 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4480 | 4437 | -10% | -7% | 4299 | -18% | -31% | 3606 | -28% | -43% | 14% of 4442 | +21277% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1268 | 1257 | -3% | -1% | 1231 | -25% | -9% | 1070 | -27% | -18% | 16% of 1257 | +74098% |
| pass | 3212 | 3180 | -12% | -12% | 3068 | -15% | -37% | 2536 | -29% | -49% | 14% of 3185 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2462 | 2431 | -12% | -49% | 2327 | -23% | -60% | 1847 | -41% | -65% | 15% of 2433 | +121% |
| yes | 2018 | 2006 | -7% | -0% | 1972 | -11% | -2% | 1759 | -15% | -4% | 13% of 2009 | +46242% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2542 | 2503 | -10% | -43% | 2385 | -21% | -57% | 1880 | -39% | -63% | 18% of 2508 | +119% |
| yes | 1924 | 1920 | -10% | -1% | 1900 | -13% | -3% | 1726 | -16% | -4% | 9% of 1920 | +47994% |
