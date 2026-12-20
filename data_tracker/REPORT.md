# Coin tracker

Updated 2026-12-20 22:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14508 (each once, at first sight)
- Scam filter: 10212 pass, 4296 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4091 | 4082 | -16% | -4% | 4057 | -28% | -17% | 3997 | -32% | -29% | 20% of 4082 | +22516% |
| soltracker | 9430 | 9401 | -18% | -51% | 9264 | -30% | -60% | 8919 | -34% | -64% | 15% of 9408 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14508 | 14466 | -17% | -39% | 14306 | -29% | -56% | 13903 | -33% | -61% | 18% of 14477 | +6458% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4296 | 4278 | -12% | -31% | 4221 | -37% | -60% | 4085 | -38% | -65% | 23% of 4282 | +21676% |
| pass | 10212 | 10188 | -19% | -41% | 10085 | -26% | -55% | 9818 | -31% | -60% | 16% of 10195 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10763 | 10733 | -20% | -51% | 10584 | -31% | -61% | 10226 | -35% | -65% | 17% of 10741 | +104% |
| yes | 3745 | 3733 | -10% | -1% | 3722 | -22% | -6% | 3677 | -27% | -14% | 22% of 3736 | +24532% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10391 | 10358 | -17% | -48% | 10223 | -29% | -59% | 9880 | -34% | -63% | 18% of 10369 | +104% |
| yes | 4091 | 4082 | -16% | -4% | 4057 | -28% | -17% | 3997 | -32% | -29% | 20% of 4082 | +22516% |
