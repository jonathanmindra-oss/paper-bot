# Coin tracker

Updated 2026-12-04 17:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4716 (each once, at first sight)
- Scam filter: 3391 pass, 1325 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 794 | 785 | -6% | -9% | 718 | -32% | -36% | 589 | -48% | -66% | 33% of 789 | +72% |
| jup_trend | 1962 | 1954 | -10% | -1% | 1927 | -14% | -3% | 1772 | -17% | -4% | 10% of 1954 | +47321% |
| soltracker | 2088 | 2048 | -12% | -50% | 1968 | -20% | -59% | 1601 | -39% | -64% | 13% of 2049 | +131% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4716 | 4661 | -10% | -7% | 4493 | -18% | -31% | 3848 | -29% | -46% | 15% of 4666 | +20361% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1325 | 1318 | -4% | -1% | 1272 | -25% | -10% | 1129 | -28% | -21% | 16% of 1318 | +71714% |
| pass | 3391 | 3343 | -13% | -12% | 3221 | -15% | -38% | 2719 | -30% | -50% | 14% of 3348 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2643 | 2597 | -13% | -48% | 2474 | -23% | -59% | 2020 | -41% | -65% | 15% of 2599 | +118% |
| yes | 2073 | 2064 | -7% | -0% | 2019 | -12% | -2% | 1828 | -16% | -4% | 14% of 2067 | +45166% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2740 | 2693 | -11% | -41% | 2552 | -21% | -56% | 2062 | -40% | -63% | 18% of 2698 | +115% |
| yes | 1962 | 1954 | -10% | -1% | 1927 | -14% | -3% | 1772 | -17% | -4% | 10% of 1954 | +47321% |
