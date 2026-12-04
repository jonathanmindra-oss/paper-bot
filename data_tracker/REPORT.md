# Coin tracker

Updated 2026-12-04 11:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4498 (each once, at first sight)
- Scam filter: 3225 pass, 1273 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 722 | 711 | -4% | -10% | 673 | -34% | -42% | 530 | -50% | -69% | 35% of 715 | +76% |
| jup_trend | 1928 | 1922 | -10% | -1% | 1903 | -14% | -3% | 1729 | -16% | -4% | 9% of 1922 | +47918% |
| soltracker | 1968 | 1945 | -11% | -50% | 1867 | -19% | -60% | 1473 | -37% | -63% | 13% of 1946 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4498 | 4458 | -10% | -7% | 4323 | -18% | -31% | 3621 | -28% | -44% | 14% of 4463 | +21159% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1273 | 1262 | -3% | -1% | 1233 | -25% | -9% | 1077 | -27% | -18% | 16% of 1262 | +73978% |
| pass | 3225 | 3196 | -12% | -11% | 3090 | -15% | -37% | 2544 | -29% | -49% | 14% of 3201 | +83% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2475 | 2447 | -12% | -48% | 2343 | -23% | -60% | 1858 | -41% | -65% | 15% of 2449 | +120% |
| yes | 2023 | 2011 | -7% | -0% | 1980 | -11% | -2% | 1763 | -15% | -4% | 13% of 2014 | +46056% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2556 | 2522 | -10% | -43% | 2406 | -21% | -57% | 1892 | -39% | -63% | 18% of 2527 | +118% |
| yes | 1928 | 1922 | -10% | -1% | 1903 | -14% | -3% | 1729 | -16% | -4% | 9% of 1922 | +47918% |
