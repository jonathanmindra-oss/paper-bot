# Coin tracker

Updated 2026-12-20 06:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14088 (each once, at first sight)
- Scam filter: 9944 pass, 4144 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4030 | 4022 | -16% | -4% | 3999 | -28% | -16% | 3929 | -32% | -28% | 20% of 4022 | +22841% |
| soltracker | 9068 | 9051 | -18% | -51% | 8957 | -30% | -60% | 8599 | -35% | -64% | 16% of 9058 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14088 | 14059 | -17% | -39% | 13943 | -29% | -56% | 13519 | -34% | -61% | 18% of 14070 | +6624% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4144 | 4132 | -11% | -31% | 4101 | -37% | -60% | 3927 | -41% | -65% | 23% of 4136 | +22307% |
| pass | 9944 | 9927 | -19% | -40% | 9842 | -26% | -55% | 9592 | -31% | -60% | 16% of 9934 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10383 | 10365 | -20% | -51% | 10264 | -31% | -61% | 9884 | -36% | -65% | 17% of 10373 | +104% |
| yes | 3705 | 3694 | -10% | -1% | 3679 | -22% | -6% | 3635 | -27% | -13% | 22% of 3697 | +24818% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10032 | 10011 | -17% | -48% | 9918 | -29% | -59% | 9564 | -35% | -63% | 18% of 10022 | +104% |
| yes | 4030 | 4022 | -16% | -4% | 3999 | -28% | -16% | 3929 | -32% | -28% | 20% of 4022 | +22841% |
