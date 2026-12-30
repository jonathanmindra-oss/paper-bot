# Coin tracker

Updated 2026-12-30 13:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20388 (each once, at first sight)
- Scam filter: 13908 pass, 6480 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5267 | 5261 | -18% | -11% | 5245 | -31% | -39% | 5133 | -35% | -56% | 23% of 5261 | +18158% |
| soltracker | 14211 | 14190 | -20% | -51% | 14111 | -33% | -60% | 13703 | -37% | -64% | 16% of 14197 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20388 | 20357 | -18% | -44% | 20263 | -32% | -58% | 19749 | -36% | -63% | 18% of 20368 | +4773% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6480 | 6470 | -15% | -40% | 6433 | -40% | -61% | 6240 | -43% | -65% | 23% of 6474 | +14259% |
| pass | 13908 | 13887 | -20% | -44% | 13830 | -29% | -56% | 13509 | -32% | -61% | 16% of 13894 | +359% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15846 | 15823 | -21% | -51% | 15738 | -35% | -61% | 15306 | -38% | -65% | 17% of 15831 | +99% |
| yes | 4542 | 4534 | -11% | -2% | 4525 | -24% | -12% | 4443 | -28% | -21% | 24% of 4537 | +21031% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15095 | 15070 | -19% | -49% | 14992 | -33% | -59% | 14590 | -36% | -63% | 17% of 15081 | +99% |
| yes | 5267 | 5261 | -18% | -11% | 5245 | -31% | -39% | 5133 | -35% | -56% | 23% of 5261 | +18158% |
