# Coin tracker

Updated 2026-12-01 13:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1951 (each once, at first sight)
- Scam filter: 1316 pass, 635 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 205 | 196 | -25% | -32% | 162 | -46% | -58% | 76 | -50% | -67% | 29% of 198 | +55% |
| jup_trend | 1129 | 1102 | -4% | -0% | 1063 | -8% | -1% | 663 | -5% | +0% | 4% of 1102 | +85742% |
| soltracker | 664 | 648 | -21% | -46% | 588 | -34% | -59% | 248 | -33% | -62% | 12% of 648 | +75% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1951 | 1905 | -12% | -2% | 1776 | -19% | -6% | 975 | -15% | -5% | 9% of 1907 | +51349% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 635 | 629 | -5% | -0% | 588 | -14% | -1% | 348 | -11% | -1% | 12% of 629 | +155022% |
| pass | 1316 | 1276 | -15% | -4% | 1188 | -22% | -11% | 627 | -17% | -9% | 8% of 1278 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 817 | 798 | -24% | -49% | 716 | -37% | -60% | 297 | -36% | -63% | 14% of 799 | +73% |
| yes | 1134 | 1107 | -3% | -0% | 1060 | -7% | -1% | 678 | -6% | +0% | 6% of 1108 | +85983% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 822 | 803 | -22% | -44% | 713 | -35% | -58% | 312 | -36% | -63% | 16% of 805 | +71% |
| yes | 1129 | 1102 | -4% | -0% | 1063 | -8% | -1% | 663 | -5% | +0% | 4% of 1102 | +85742% |
