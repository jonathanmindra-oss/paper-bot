# Coin tracker

Updated 2026-12-20 02:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14031 (each once, at first sight)
- Scam filter: 9907 pass, 4124 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4016 | 4008 | -16% | -4% | 3980 | -27% | -16% | 3912 | -32% | -28% | 20% of 4008 | +22950% |
| soltracker | 9025 | 9001 | -18% | -51% | 8861 | -30% | -60% | 8584 | -35% | -64% | 16% of 9008 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14031 | 13995 | -17% | -39% | 13830 | -29% | -56% | 13487 | -34% | -61% | 18% of 14006 | +6677% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4124 | 4112 | -11% | -30% | 4056 | -37% | -60% | 3920 | -41% | -65% | 23% of 4116 | +22554% |
| pass | 9907 | 9883 | -19% | -40% | 9774 | -25% | -55% | 9567 | -31% | -60% | 16% of 9890 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10339 | 10311 | -20% | -51% | 10161 | -31% | -61% | 9862 | -36% | -65% | 17% of 10319 | +104% |
| yes | 3692 | 3684 | -10% | -1% | 3669 | -22% | -6% | 3625 | -27% | -13% | 22% of 3687 | +24886% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9989 | 9961 | -17% | -48% | 9824 | -29% | -59% | 9549 | -35% | -63% | 18% of 9972 | +104% |
| yes | 4016 | 4008 | -16% | -4% | 3980 | -27% | -16% | 3912 | -32% | -28% | 20% of 4008 | +22950% |
