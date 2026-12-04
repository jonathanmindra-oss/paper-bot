# Coin tracker

Updated 2026-12-04 01:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4189 (each once, at first sight)
- Scam filter: 2980 pass, 1209 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 647 | 636 | -5% | -18% | 601 | -38% | -51% | 442 | -50% | -70% | 34% of 640 | +83% |
| jup_trend | 1863 | 1855 | -9% | -0% | 1804 | -12% | -2% | 1595 | -16% | -4% | 9% of 1855 | +50545% |
| soltracker | 1797 | 1776 | -11% | -51% | 1643 | -20% | -60% | 1319 | -36% | -63% | 12% of 1777 | +126% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4189 | 4150 | -10% | -7% | 3934 | -18% | -29% | 3254 | -27% | -42% | 14% of 4155 | +23240% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1209 | 1201 | -3% | -1% | 1153 | -25% | -9% | 969 | -25% | -15% | 16% of 1201 | +79107% |
| pass | 2980 | 2949 | -13% | -12% | 2781 | -15% | -36% | 2285 | -28% | -47% | 13% of 2954 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2255 | 2230 | -12% | -50% | 2072 | -25% | -60% | 1648 | -39% | -65% | 15% of 2232 | +116% |
| yes | 1934 | 1920 | -7% | -0% | 1862 | -11% | -2% | 1606 | -14% | -3% | 12% of 1923 | +48972% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2312 | 2281 | -10% | -45% | 2116 | -23% | -58% | 1659 | -38% | -63% | 18% of 2286 | +115% |
| yes | 1863 | 1855 | -9% | -0% | 1804 | -12% | -2% | 1595 | -16% | -4% | 9% of 1855 | +50545% |
