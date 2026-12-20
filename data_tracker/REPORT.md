# Coin tracker

Updated 2026-12-20 04:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14051 (each once, at first sight)
- Scam filter: 9923 pass, 4128 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4021 | 4017 | -16% | -4% | 3991 | -27% | -16% | 3919 | -32% | -28% | 20% of 4017 | +22887% |
| soltracker | 9040 | 9018 | -18% | -51% | 8908 | -30% | -60% | 8588 | -35% | -64% | 16% of 9025 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14051 | 14021 | -17% | -39% | 13886 | -29% | -56% | 13498 | -34% | -61% | 18% of 14032 | +6651% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4128 | 4120 | -11% | -30% | 4078 | -37% | -60% | 3921 | -41% | -65% | 23% of 4124 | +22432% |
| pass | 9923 | 9901 | -19% | -40% | 9808 | -25% | -55% | 9577 | -31% | -60% | 16% of 9908 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10354 | 10331 | -20% | -51% | 10213 | -31% | -61% | 9870 | -36% | -65% | 17% of 10339 | +104% |
| yes | 3697 | 3690 | -10% | -1% | 3673 | -22% | -6% | 3628 | -27% | -13% | 22% of 3693 | +24859% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10004 | 9978 | -17% | -48% | 9869 | -29% | -59% | 9553 | -35% | -63% | 18% of 9989 | +104% |
| yes | 4021 | 4017 | -16% | -4% | 3991 | -27% | -16% | 3919 | -32% | -28% | 20% of 4017 | +22887% |
