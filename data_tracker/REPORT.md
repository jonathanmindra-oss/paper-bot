# Coin tracker

Updated 2026-12-30 13:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20389 (each once, at first sight)
- Scam filter: 13909 pass, 6480 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5268 | 5261 | -18% | -11% | 5247 | -31% | -39% | 5134 | -35% | -56% | 23% of 5261 | +18151% |
| soltracker | 14211 | 14190 | -20% | -51% | 14111 | -33% | -60% | 13703 | -37% | -64% | 16% of 14197 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20389 | 20357 | -18% | -44% | 20265 | -32% | -58% | 19750 | -36% | -63% | 18% of 20368 | +4772% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6480 | 6470 | -15% | -40% | 6434 | -40% | -61% | 6240 | -43% | -65% | 23% of 6474 | +14256% |
| pass | 13909 | 13887 | -20% | -44% | 13831 | -29% | -56% | 13510 | -32% | -61% | 16% of 13894 | +359% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15847 | 15823 | -21% | -51% | 15739 | -35% | -61% | 15307 | -38% | -65% | 17% of 15831 | +99% |
| yes | 4542 | 4534 | -11% | -2% | 4526 | -24% | -12% | 4443 | -28% | -21% | 24% of 4537 | +21027% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15095 | 15070 | -19% | -49% | 14992 | -33% | -59% | 14590 | -36% | -63% | 17% of 15081 | +99% |
| yes | 5268 | 5261 | -18% | -11% | 5247 | -31% | -39% | 5134 | -35% | -56% | 23% of 5261 | +18151% |
