# Coin tracker

Updated 2026-12-21 07:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14697 (each once, at first sight)
- Scam filter: 10332 pass, 4365 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4127 | 4124 | -16% | -4% | 4101 | -27% | -18% | 4034 | -32% | -30% | 20% of 4124 | +22276% |
| soltracker | 9587 | 9568 | -18% | -51% | 9475 | -30% | -60% | 9082 | -34% | -64% | 16% of 9575 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14697 | 14672 | -17% | -39% | 14559 | -29% | -56% | 14102 | -33% | -61% | 18% of 14683 | +6348% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4365 | 4354 | -11% | -31% | 4319 | -37% | -60% | 4152 | -38% | -65% | 23% of 4358 | +21188% |
| pass | 10332 | 10318 | -19% | -41% | 10240 | -25% | -55% | 9950 | -31% | -60% | 16% of 10325 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10931 | 10909 | -19% | -51% | 10811 | -31% | -61% | 10397 | -36% | -65% | 17% of 10917 | +104% |
| yes | 3766 | 3763 | -10% | -1% | 3748 | -22% | -6% | 3705 | -27% | -14% | 23% of 3766 | +24363% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10544 | 10522 | -17% | -48% | 10432 | -29% | -59% | 10042 | -34% | -63% | 18% of 10533 | +104% |
| yes | 4127 | 4124 | -16% | -4% | 4101 | -27% | -18% | 4034 | -32% | -30% | 20% of 4124 | +22276% |
