# Coin tracker

Updated 2026-12-04 01:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4191 (each once, at first sight)
- Scam filter: 2982 pass, 1209 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 649 | 637 | -5% | -17% | 602 | -38% | -51% | 444 | -50% | -70% | 34% of 641 | +83% |
| jup_trend | 1863 | 1856 | -9% | -0% | 1805 | -12% | -2% | 1596 | -16% | -4% | 9% of 1856 | +50517% |
| soltracker | 1797 | 1776 | -11% | -51% | 1650 | -20% | -60% | 1319 | -36% | -63% | 12% of 1777 | +126% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4191 | 4152 | -10% | -7% | 3943 | -18% | -29% | 3257 | -27% | -42% | 14% of 4157 | +23187% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1209 | 1202 | -3% | -1% | 1155 | -25% | -8% | 971 | -25% | -15% | 16% of 1202 | +78970% |
| pass | 2982 | 2950 | -13% | -12% | 2788 | -15% | -36% | 2286 | -28% | -47% | 13% of 2955 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2257 | 2230 | -12% | -50% | 2079 | -25% | -60% | 1650 | -39% | -65% | 15% of 2232 | +116% |
| yes | 1934 | 1922 | -6% | -0% | 1864 | -11% | -2% | 1607 | -14% | -3% | 12% of 1925 | +48920% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2314 | 2282 | -10% | -45% | 2124 | -23% | -58% | 1661 | -38% | -63% | 18% of 2287 | +115% |
| yes | 1863 | 1856 | -9% | -0% | 1805 | -12% | -2% | 1596 | -16% | -4% | 9% of 1856 | +50517% |
