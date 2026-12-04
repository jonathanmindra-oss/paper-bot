# Coin tracker

Updated 2026-12-04 17:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4711 (each once, at first sight)
- Scam filter: 3386 pass, 1325 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 793 | 777 | -6% | -9% | 716 | -32% | -36% | 586 | -48% | -67% | 33% of 781 | +72% |
| jup_trend | 1958 | 1953 | -10% | -1% | 1924 | -14% | -3% | 1767 | -17% | -4% | 10% of 1953 | +47395% |
| soltracker | 2088 | 2048 | -12% | -50% | 1968 | -20% | -59% | 1588 | -39% | -64% | 13% of 2049 | +131% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4711 | 4652 | -10% | -7% | 4488 | -18% | -32% | 3827 | -29% | -46% | 15% of 4657 | +20384% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1325 | 1316 | -4% | -1% | 1271 | -25% | -10% | 1129 | -28% | -21% | 16% of 1316 | +71770% |
| pass | 3386 | 3336 | -13% | -12% | 3217 | -15% | -38% | 2698 | -30% | -50% | 14% of 3341 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2642 | 2592 | -13% | -48% | 2473 | -23% | -59% | 2005 | -42% | -65% | 15% of 2594 | +118% |
| yes | 2069 | 2060 | -7% | -0% | 2015 | -12% | -2% | 1822 | -16% | -4% | 14% of 2063 | +45256% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2739 | 2685 | -11% | -42% | 2550 | -21% | -56% | 2060 | -40% | -63% | 18% of 2690 | +116% |
| yes | 1958 | 1953 | -10% | -1% | 1924 | -14% | -3% | 1767 | -17% | -4% | 10% of 1953 | +47395% |
