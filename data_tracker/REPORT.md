# Coin tracker

Updated 2026-12-04 01:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4198 (each once, at first sight)
- Scam filter: 2987 pass, 1211 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 651 | 637 | -5% | -17% | 602 | -38% | -51% | 445 | -50% | -70% | 34% of 641 | +83% |
| jup_trend | 1868 | 1856 | -9% | -0% | 1806 | -12% | -2% | 1597 | -16% | -4% | 9% of 1856 | +50489% |
| soltracker | 1797 | 1776 | -11% | -51% | 1650 | -20% | -60% | 1319 | -36% | -63% | 12% of 1777 | +126% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4198 | 4152 | -10% | -7% | 3944 | -18% | -29% | 3259 | -27% | -42% | 14% of 4157 | +23181% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1211 | 1202 | -3% | -1% | 1155 | -25% | -8% | 972 | -25% | -15% | 16% of 1202 | +78970% |
| pass | 2987 | 2950 | -13% | -12% | 2789 | -15% | -36% | 2287 | -28% | -47% | 13% of 2955 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2257 | 2230 | -12% | -50% | 2079 | -25% | -60% | 1651 | -39% | -65% | 15% of 2232 | +116% |
| yes | 1941 | 1922 | -6% | -0% | 1865 | -11% | -2% | 1608 | -14% | -3% | 12% of 1925 | +48894% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2316 | 2282 | -10% | -45% | 2124 | -23% | -58% | 1662 | -38% | -63% | 18% of 2287 | +115% |
| yes | 1868 | 1856 | -9% | -0% | 1806 | -12% | -2% | 1597 | -16% | -4% | 9% of 1856 | +50489% |
