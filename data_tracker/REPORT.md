# Coin tracker

Updated 2026-12-20 13:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14240 (each once, at first sight)
- Scam filter: 10038 pass, 4202 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4046 | 4045 | -16% | -4% | 4034 | -28% | -17% | 3944 | -32% | -28% | 20% of 4045 | +22643% |
| soltracker | 9204 | 9172 | -19% | -51% | 9090 | -30% | -60% | 8710 | -35% | -64% | 16% of 9179 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14240 | 14203 | -17% | -39% | 14110 | -29% | -56% | 13644 | -34% | -61% | 18% of 14214 | +6547% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4202 | 4189 | -12% | -31% | 4153 | -37% | -60% | 3982 | -41% | -65% | 23% of 4193 | +22030% |
| pass | 10038 | 10014 | -19% | -40% | 9957 | -26% | -55% | 9662 | -31% | -60% | 16% of 10021 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10522 | 10488 | -20% | -51% | 10405 | -31% | -61% | 9997 | -36% | -65% | 17% of 10496 | +104% |
| yes | 3718 | 3715 | -10% | -1% | 3705 | -22% | -6% | 3647 | -26% | -14% | 22% of 3718 | +24644% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10168 | 10132 | -17% | -48% | 10050 | -29% | -59% | 9674 | -35% | -63% | 18% of 10143 | +104% |
| yes | 4046 | 4045 | -16% | -4% | 4034 | -28% | -17% | 3944 | -32% | -28% | 20% of 4045 | +22643% |
