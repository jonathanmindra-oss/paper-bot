# Coin tracker

Updated 2026-12-04 18:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4736 (each once, at first sight)
- Scam filter: 3407 pass, 1329 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 800 | 789 | -6% | -9% | 721 | -32% | -36% | 592 | -48% | -66% | 34% of 793 | +72% |
| jup_trend | 1969 | 1958 | -10% | -1% | 1930 | -14% | -3% | 1785 | -17% | -4% | 10% of 1958 | +47248% |
| soltracker | 2095 | 2087 | -12% | -50% | 1978 | -20% | -59% | 1613 | -39% | -64% | 13% of 2088 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4736 | 4706 | -11% | -7% | 4509 | -18% | -32% | 3876 | -29% | -46% | 15% of 4711 | +20289% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1329 | 1325 | -4% | -1% | 1276 | -25% | -10% | 1139 | -28% | -21% | 16% of 1325 | +71489% |
| pass | 3407 | 3381 | -13% | -13% | 3233 | -15% | -38% | 2737 | -30% | -50% | 14% of 3386 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2654 | 2640 | -13% | -48% | 2487 | -24% | -59% | 2034 | -41% | -65% | 15% of 2642 | +118% |
| yes | 2082 | 2066 | -7% | -0% | 2022 | -12% | -2% | 1842 | -16% | -4% | 14% of 2069 | +45099% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2753 | 2734 | -11% | -41% | 2565 | -21% | -56% | 2077 | -40% | -63% | 18% of 2739 | +115% |
| yes | 1969 | 1958 | -10% | -1% | 1930 | -14% | -3% | 1785 | -17% | -4% | 10% of 1958 | +47248% |
