# Coin tracker

Updated 2026-12-21 00:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14537 (each once, at first sight)
- Scam filter: 10230 pass, 4307 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4098 | 4093 | -16% | -4% | 4063 | -28% | -17% | 4000 | -32% | -29% | 20% of 4093 | +22482% |
| soltracker | 9452 | 9423 | -18% | -51% | 9304 | -30% | -60% | 8971 | -34% | -64% | 16% of 9430 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14537 | 14499 | -17% | -39% | 14352 | -29% | -56% | 13958 | -33% | -61% | 18% of 14510 | +6438% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4307 | 4292 | -11% | -31% | 4234 | -37% | -60% | 4103 | -38% | -65% | 23% of 4296 | +21610% |
| pass | 10230 | 10207 | -19% | -41% | 10118 | -26% | -55% | 9855 | -31% | -60% | 16% of 10214 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10789 | 10757 | -19% | -51% | 10630 | -31% | -61% | 10278 | -35% | -65% | 17% of 10765 | +104% |
| yes | 3748 | 3742 | -10% | -1% | 3722 | -22% | -6% | 3680 | -27% | -14% | 22% of 3745 | +24532% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10413 | 10380 | -17% | -48% | 10263 | -29% | -59% | 9932 | -34% | -63% | 18% of 10391 | +104% |
| yes | 4098 | 4093 | -16% | -4% | 4063 | -28% | -17% | 4000 | -32% | -29% | 20% of 4093 | +22482% |
