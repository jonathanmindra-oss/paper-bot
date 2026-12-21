# Coin tracker

Updated 2026-12-21 00:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14539 (each once, at first sight)
- Scam filter: 10231 pass, 4308 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4100 | 4097 | -16% | -4% | 4065 | -27% | -17% | 4002 | -32% | -30% | 20% of 4097 | +22472% |
| soltracker | 9452 | 9432 | -18% | -51% | 9304 | -30% | -60% | 8971 | -34% | -64% | 16% of 9439 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14539 | 14512 | -17% | -39% | 14354 | -29% | -56% | 13960 | -33% | -61% | 18% of 14523 | +6437% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4308 | 4298 | -11% | -31% | 4234 | -37% | -60% | 4103 | -38% | -65% | 23% of 4302 | +21610% |
| pass | 10231 | 10214 | -19% | -41% | 10120 | -26% | -55% | 9857 | -31% | -60% | 16% of 10221 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10789 | 10768 | -19% | -51% | 10631 | -31% | -61% | 10278 | -35% | -65% | 17% of 10776 | +104% |
| yes | 3750 | 3744 | -10% | -1% | 3723 | -22% | -6% | 3682 | -27% | -14% | 22% of 3747 | +24526% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10413 | 10389 | -17% | -48% | 10263 | -29% | -59% | 9932 | -34% | -63% | 18% of 10400 | +104% |
| yes | 4100 | 4097 | -16% | -4% | 4065 | -27% | -17% | 4002 | -32% | -30% | 20% of 4097 | +22472% |
