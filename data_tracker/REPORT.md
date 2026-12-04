# Coin tracker

Updated 2026-12-04 19:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4773 (each once, at first sight)
- Scam filter: 3435 pass, 1338 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 802 | 796 | -6% | -9% | 727 | -32% | -36% | 601 | -48% | -66% | 34% of 800 | +72% |
| jup_trend | 1978 | 1969 | -10% | -1% | 1932 | -14% | -3% | 1800 | -17% | -4% | 10% of 1969 | +47199% |
| soltracker | 2121 | 2094 | -12% | -50% | 1993 | -20% | -59% | 1643 | -39% | -63% | 13% of 2095 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4773 | 4731 | -11% | -7% | 4531 | -18% | -32% | 3930 | -29% | -46% | 15% of 4736 | +20191% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1338 | 1329 | -4% | -1% | 1281 | -25% | -10% | 1151 | -28% | -21% | 17% of 1329 | +71211% |
| pass | 3435 | 3402 | -13% | -13% | 3250 | -16% | -38% | 2779 | -30% | -50% | 14% of 3407 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2685 | 2652 | -13% | -48% | 2502 | -24% | -59% | 2070 | -41% | -64% | 15% of 2654 | +117% |
| yes | 2088 | 2079 | -7% | -0% | 2029 | -12% | -2% | 1860 | -16% | -4% | 14% of 2082 | +44944% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2781 | 2748 | -11% | -40% | 2585 | -22% | -56% | 2116 | -40% | -63% | 18% of 2753 | +115% |
| yes | 1978 | 1969 | -10% | -1% | 1932 | -14% | -3% | 1800 | -17% | -4% | 10% of 1969 | +47199% |
