# Coin tracker

Updated 2026-12-21 03:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14630 (each once, at first sight)
- Scam filter: 10293 pass, 4337 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4114 | 4107 | -16% | -4% | 4082 | -28% | -18% | 4020 | -32% | -30% | 20% of 4107 | +22379% |
| soltracker | 9531 | 9503 | -18% | -51% | 9403 | -30% | -60% | 9036 | -34% | -64% | 16% of 9510 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14630 | 14593 | -17% | -39% | 14468 | -29% | -56% | 14042 | -33% | -61% | 18% of 14604 | +6387% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4337 | 4326 | -11% | -31% | 4278 | -37% | -60% | 4125 | -38% | -65% | 23% of 4330 | +21389% |
| pass | 10293 | 10267 | -19% | -41% | 10190 | -26% | -55% | 9917 | -31% | -60% | 16% of 10274 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10871 | 10840 | -19% | -51% | 10735 | -31% | -61% | 10349 | -36% | -65% | 17% of 10848 | +104% |
| yes | 3759 | 3753 | -10% | -1% | 3733 | -22% | -6% | 3693 | -27% | -14% | 23% of 3756 | +24460% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10490 | 10460 | -17% | -48% | 10360 | -29% | -59% | 9996 | -34% | -63% | 18% of 10471 | +104% |
| yes | 4114 | 4107 | -16% | -4% | 4082 | -28% | -18% | 4020 | -32% | -30% | 20% of 4107 | +22379% |
