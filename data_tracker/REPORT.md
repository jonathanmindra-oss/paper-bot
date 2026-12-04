# Coin tracker

Updated 2026-12-04 01:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4188 (each once, at first sight)
- Scam filter: 2979 pass, 1209 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 646 | 635 | -5% | -18% | 601 | -38% | -51% | 441 | -50% | -70% | 34% of 639 | +83% |
| jup_trend | 1863 | 1855 | -9% | -0% | 1803 | -12% | -2% | 1594 | -16% | -4% | 9% of 1855 | +50573% |
| soltracker | 1797 | 1776 | -11% | -51% | 1643 | -20% | -60% | 1319 | -36% | -63% | 12% of 1777 | +126% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4188 | 4149 | -10% | -7% | 3933 | -18% | -29% | 3252 | -27% | -42% | 14% of 4154 | +23246% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1209 | 1201 | -3% | -1% | 1152 | -25% | -9% | 969 | -25% | -15% | 16% of 1201 | +79176% |
| pass | 2979 | 2948 | -13% | -12% | 2781 | -15% | -36% | 2283 | -28% | -47% | 13% of 2953 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2255 | 2230 | -12% | -50% | 2072 | -25% | -60% | 1647 | -39% | -65% | 15% of 2232 | +116% |
| yes | 1933 | 1919 | -7% | -0% | 1861 | -11% | -2% | 1605 | -14% | -3% | 12% of 1922 | +48999% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2311 | 2280 | -10% | -45% | 2116 | -23% | -58% | 1658 | -38% | -63% | 18% of 2285 | +115% |
| yes | 1863 | 1855 | -9% | -0% | 1803 | -12% | -2% | 1594 | -16% | -4% | 9% of 1855 | +50573% |
