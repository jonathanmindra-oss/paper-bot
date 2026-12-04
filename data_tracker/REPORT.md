# Coin tracker

Updated 2026-12-04 19:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4789 (each once, at first sight)
- Scam filter: 3444 pass, 1345 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 803 | 796 | -6% | -9% | 728 | -32% | -36% | 601 | -48% | -66% | 34% of 800 | +71% |
| jup_trend | 1979 | 1972 | -10% | -1% | 1933 | -14% | -3% | 1804 | -17% | -4% | 10% of 1972 | +47174% |
| soltracker | 2136 | 2105 | -12% | -50% | 1999 | -20% | -59% | 1643 | -39% | -63% | 13% of 2107 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4789 | 4745 | -11% | -8% | 4538 | -18% | -32% | 3934 | -29% | -46% | 15% of 4751 | +20160% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1345 | 1335 | -5% | -2% | 1282 | -25% | -10% | 1153 | -28% | -21% | 17% of 1335 | +71155% |
| pass | 3444 | 3410 | -13% | -13% | 3256 | -16% | -38% | 2781 | -30% | -50% | 14% of 3416 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2699 | 2663 | -13% | -48% | 2508 | -24% | -59% | 2072 | -41% | -64% | 15% of 2666 | +117% |
| yes | 2090 | 2082 | -7% | -0% | 2030 | -12% | -2% | 1862 | -16% | -4% | 14% of 2085 | +44922% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2796 | 2759 | -11% | -40% | 2591 | -22% | -56% | 2116 | -40% | -63% | 18% of 2765 | +115% |
| yes | 1979 | 1972 | -10% | -1% | 1933 | -14% | -3% | 1804 | -17% | -4% | 10% of 1972 | +47174% |
