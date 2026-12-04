# Coin tracker

Updated 2026-12-04 17:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4715 (each once, at first sight)
- Scam filter: 3390 pass, 1325 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 794 | 779 | -6% | -9% | 718 | -32% | -36% | 588 | -48% | -67% | 33% of 783 | +72% |
| jup_trend | 1961 | 1953 | -10% | -1% | 1924 | -14% | -3% | 1771 | -17% | -4% | 10% of 1953 | +47395% |
| soltracker | 2088 | 2048 | -12% | -50% | 1968 | -20% | -59% | 1601 | -39% | -64% | 13% of 2049 | +131% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4715 | 4654 | -10% | -7% | 4490 | -18% | -32% | 3846 | -29% | -46% | 15% of 4659 | +20375% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1325 | 1316 | -4% | -1% | 1271 | -25% | -10% | 1129 | -28% | -21% | 16% of 1316 | +71770% |
| pass | 3390 | 3338 | -13% | -12% | 3219 | -15% | -38% | 2717 | -30% | -50% | 14% of 3343 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2643 | 2594 | -13% | -48% | 2474 | -23% | -59% | 2018 | -41% | -65% | 15% of 2596 | +118% |
| yes | 2072 | 2060 | -7% | -0% | 2016 | -12% | -2% | 1828 | -16% | -4% | 14% of 2063 | +45234% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2740 | 2687 | -11% | -42% | 2552 | -21% | -56% | 2061 | -40% | -63% | 18% of 2692 | +115% |
| yes | 1961 | 1953 | -10% | -1% | 1924 | -14% | -3% | 1771 | -17% | -4% | 10% of 1953 | +47395% |
