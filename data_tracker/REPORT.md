# Coin tracker

Updated 2026-12-20 02:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14018 (each once, at first sight)
- Scam filter: 9900 pass, 4118 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4013 | 4007 | -16% | -4% | 3977 | -27% | -16% | 3911 | -32% | -28% | 20% of 4007 | +22968% |
| soltracker | 9015 | 8991 | -19% | -51% | 8861 | -30% | -60% | 8584 | -35% | -64% | 16% of 8998 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14018 | 13984 | -17% | -39% | 13827 | -29% | -56% | 13486 | -34% | -61% | 18% of 13995 | +6679% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4118 | 4109 | -11% | -31% | 4056 | -37% | -60% | 3920 | -41% | -65% | 23% of 4113 | +22554% |
| pass | 9900 | 9875 | -19% | -40% | 9771 | -25% | -55% | 9566 | -31% | -60% | 16% of 9882 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10328 | 10301 | -20% | -51% | 10159 | -31% | -61% | 9862 | -36% | -65% | 17% of 10309 | +104% |
| yes | 3690 | 3683 | -10% | -1% | 3668 | -22% | -6% | 3624 | -27% | -13% | 22% of 3686 | +24893% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9979 | 9951 | -17% | -48% | 9824 | -29% | -59% | 9549 | -35% | -63% | 18% of 9962 | +104% |
| yes | 4013 | 4007 | -16% | -4% | 3977 | -27% | -16% | 3911 | -32% | -28% | 20% of 4007 | +22968% |
