# Coin tracker

Updated 2026-12-20 11:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14181 (each once, at first sight)
- Scam filter: 10000 pass, 4181 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4039 | 4039 | -16% | -4% | 4023 | -28% | -17% | 3941 | -32% | -28% | 20% of 4039 | +22705% |
| soltracker | 9152 | 9126 | -19% | -51% | 9053 | -30% | -60% | 8670 | -35% | -64% | 16% of 9133 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14181 | 14151 | -17% | -39% | 14062 | -29% | -56% | 13602 | -34% | -61% | 18% of 14162 | +6569% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4181 | 4170 | -12% | -31% | 4133 | -37% | -60% | 3964 | -41% | -65% | 23% of 4174 | +22136% |
| pass | 10000 | 9981 | -19% | -40% | 9929 | -26% | -55% | 9638 | -31% | -60% | 16% of 9988 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10468 | 10441 | -20% | -51% | 10367 | -31% | -61% | 9957 | -36% | -65% | 17% of 10449 | +104% |
| yes | 3713 | 3710 | -10% | -1% | 3695 | -22% | -6% | 3645 | -27% | -14% | 22% of 3713 | +24711% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10116 | 10086 | -17% | -48% | 10013 | -29% | -59% | 9635 | -35% | -63% | 18% of 10097 | +104% |
| yes | 4039 | 4039 | -16% | -4% | 4023 | -28% | -17% | 3941 | -32% | -28% | 20% of 4039 | +22705% |
